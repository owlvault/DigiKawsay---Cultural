from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, Depends, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from .db import models
from .db.database import engine, get_db
from .db.neo4j_models import graph_ops
from .governance import pseudonymization, consent
from .services import nlp_service, ada_engine
from typing import List, Optional

app = FastAPI(title="DigiKawsay Core - Módulo de Diagnóstico Cultural")

# Enable CORS for Flutter web
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Instanciar las tablas de la base de datos
models.Base.metadata.create_all(bind=engine)

class AporteIngest(BaseModel):
    text: str
    privacy_level: str
    ada_state_id: Optional[int] = 1

@app.get("/")
async def root():
    return {"message": "DigiKawsay Core API is running", "version": "2.0"}

@app.post("/api/v1/aportes/ingest")
async def create_aporte(
    payload: AporteIngest,
    pseudonymizer: pseudonymization.Pseudonymizer = Depends(pseudonymization.get_pseudonymizer),
    consent_mgr: consent.ConsentManager = Depends(consent.get_consent_manager),
    nlp: nlp_service.NLPService = Depends(nlp_service.get_nlp_service),
    ada: ada_engine.ADAEngine = Depends(ada_engine.get_ada_engine),
    db: Session = Depends(get_db)
):
    # Dummy user_id since flutter didn't send one in MVP
    user_id = "user_device_flutter_001"
    
    # 0. Validate Consent (CP-01)
    if not consent_mgr.validate_action(payload.privacy_level):
        raise HTTPException(status_code=400, detail="Debe seleccionar un nivel de privacidad válido para continuar.")

    # 1. Pseudonymization at the edge
    user_pseudonym = user_id
    p_prefix = payload.privacy_level[:2].lower()
    if p_prefix in ["an", "se"]:
        user_pseudonym = pseudonymizer.pseudonymize(user_id)
        # Record consent for this action
        consent_mgr.record_consent(user_pseudonym, payload.privacy_level, "Provocación")

    transcription = payload.text
    
    # 2. AI Analysis via Gemini (NLP / Weberian / Sentiment)
    analysis = await nlp.analyze_sentiment_and_rationality(transcription)

    # 3. AI Graph Entities Extraction via Gemini
    graph_data = await nlp.extract_graph_entities(transcription)

    # 4. Save to Postgres DB
    # 4.1 Vector embedding for "El Espejo"
    vector_embedding = await ada.get_embedding(transcription) if transcription else None
    if not vector_embedding:
        vector_embedding = None

    # 4.2 Record in PostgreSQL
    nuevo_aporte = models.Aporte(
        user_pseudonym=user_pseudonym,
        content_text=transcription,
        content_audio_url=None, 
        privacy_level=payload.privacy_level,
        sentiment=analysis.get("sentiment"),
        rationality=analysis.get("rationality"),
        vector_embedding=vector_embedding,
        ada_state_id=payload.ada_state_id
    )
    
    db.add(nuevo_aporte)
    db.commit()
    db.refresh(nuevo_aporte)
    
    # 5. Save to Neo4j (Graph DB)
    try:
        graph_ops.create_aporte_node(nuevo_aporte.id, user_pseudonym, payload.ada_state_id)
        graph_ops.extract_and_link_entities(
            nuevo_aporte.id, 
            graph_data.get("entities", []), 
            graph_data.get("relationships", [])
        )
    except Exception as e:
        print(f"Error Neo4j: {e}")
        # Not blocking the HTTP response if graph creation fails

    return {
        "status": "Aporte recibido en Asamblea Digital",
        "pseudonym": user_pseudonym if payload.privacy_level[:2].lower() != "an" else "ANÓNIMO",
        "analysis": analysis,
        "graph_entities_extracted": len(graph_data.get("entities", [])),
        "aporte_id": nuevo_aporte.id
    }

@app.get("/api/v1/ada/status")
async def get_ada_status(engine: ada_engine.ADAEngine = Depends(ada_engine.get_ada_engine)):
    return {"current_phase": engine.current_phase.value}

@app.post("/api/v1/ada/next")
async def advance_ada_phase(engine: ada_engine.ADAEngine = Depends(ada_engine.get_ada_engine)):
    new_phase = engine.next_phase()
    return {"new_phase": new_phase.value}

@app.get("/api/v1/aportes/graph")
async def get_autoridad_map():
    # Retorna las interacciones extraídas por el agente analista en forma de grafo
    try:
        edges = graph_ops.get_autoridad_map()
        return {"status": "success", "edges": edges}
    except Exception as e:
        print(f"Error fetching map: {e}")
        return {"status": "error", "edges": []}
