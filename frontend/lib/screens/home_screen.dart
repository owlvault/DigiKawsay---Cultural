import 'package:flutter/material.dart';
import '../theme.dart';
import 'ingesta_screen.dart';
import 'mapa_screen.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: SentipensanteTheme.niebla,
      body: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 800),
          child: Padding(
            padding: const EdgeInsets.all(32.0),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const Icon(
                  Icons.psychology_outlined,
                  size: 80,
                  color: SentipensanteTheme.musgo,
                ),
                const SizedBox(height: 24),
                Text(
                  'Asamblea Digital Asincrónica',
                  textAlign: TextAlign.center,
                  style: Theme.of(context).textTheme.displayLarge?.copyWith(
                        color: SentipensanteTheme.tierraOscura,
                      ),
                ),
                const SizedBox(height: 16),
                Text(
                  'Soberanía del Sentir. Un espacio seguro para compartir tu cosmovisión y construir el Mapa de Autoridad Cultural.',
                  textAlign: TextAlign.center,
                  style: Theme.of(context).textTheme.bodyLarge,
                ),
                const SizedBox(height: 48),
                Card(
                  elevation: 4,
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(24),
                  ),
                  child: Padding(
                    padding: const EdgeInsets.all(32.0),
                    child: Column(
                      children: [
                        Text(
                          'Fase Actual: Provocación',
                          style: Theme.of(context).textTheme.headlineMedium,
                        ),
                        const SizedBox(height: 16),
                        Text(
                          '¿Cómo describirías la relación entre tu comunidad y el entorno natural en los últimos 10 años?',
                          textAlign: TextAlign.center,
                          style: Theme.of(context)
                              .textTheme
                              .bodyLarge
                              ?.copyWith(fontStyle: FontStyle.italic),
                        ),
                        const SizedBox(height: 32),
                        ElevatedButton.icon(
                          onPressed: () {
                            Navigator.push(
                              context,
                              MaterialPageRoute(
                                builder: (context) => const IngestaScreen(),
                              ),
                            );
                          },
                          icon: const Icon(Icons.add_comment_rounded),
                          label: const Text('Comenzar a Aportar'),
                          style: ElevatedButton.styleFrom(
                            padding: const EdgeInsets.symmetric(
                              horizontal: 32,
                              vertical: 20,
                            ),
                            backgroundColor: SentipensanteTheme.arcilla,
                          ),
                        ),
                        const SizedBox(height: 16),
                        OutlinedButton.icon(
                          onPressed: () {
                            Navigator.push(
                              context,
                              MaterialPageRoute(
                                builder: (context) =>
                                    const MapaAutoridadScreen(),
                              ),
                            );
                          },
                          icon: const Icon(Icons.map_rounded),
                          label: const Text('Ver Mapa de Autoridad'),
                          style: OutlinedButton.styleFrom(
                            padding: const EdgeInsets.symmetric(
                              horizontal: 32,
                              vertical: 16,
                            ),
                            foregroundColor: SentipensanteTheme.musgo,
                            side: const BorderSide(
                                color: SentipensanteTheme.musgo),
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
