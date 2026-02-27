import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';
import '../theme.dart';

class MapaAutoridadScreen extends StatefulWidget {
  const MapaAutoridadScreen({super.key});

  @override
  State<MapaAutoridadScreen> createState() => _MapaAutoridadScreenState();
}

class _MapaAutoridadScreenState extends State<MapaAutoridadScreen> {
  bool _isLoading = true;
  List<dynamic> _edges = [];
  String? _error;

  @override
  void initState() {
    super.initState();
    _fetchGraphData();
  }

  Future<void> _fetchGraphData() async {
    try {
      final response = await http.get(
        Uri.parse('http://127.0.0.1:8000/api/v1/aportes/graph'),
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        if (data['status'] == 'success') {
          setState(() {
            _edges = data['edges'];
            _isLoading = false;
          });
        } else {
          setState(() {
            _error = 'Error en los datos: ${data['status']}';
            _isLoading = false;
          });
        }
      } else {
        setState(() {
          _error = 'Error del servidor: ${response.statusCode}';
          _isLoading = false;
        });
      }
    } catch (e) {
      setState(() {
        _error = 'Error de conexión: $e';
        _isLoading = false;
      });
    }
  }

  IconData _getIconForType(List<dynamic>? labels) {
    if (labels == null || labels.isEmpty) return Icons.circle;
    if (labels.contains('User')) return Icons.person;
    if (labels.contains('Aporte')) return Icons.comment;
    if (labels.contains('Entity')) return Icons.account_balance;
    return Icons.circle;
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: SentipensanteTheme.niebla,
      appBar: AppBar(
        title: const Text('Mapa de Autoridad Cultural'),
        backgroundColor: SentipensanteTheme.musgo,
        foregroundColor: Colors.white,
      ),
      body: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 800),
          child: Padding(
            padding: const EdgeInsets.all(32.0),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const Icon(
                  Icons.account_tree_outlined,
                  size: 64,
                  color: SentipensanteTheme.musgo,
                ),
                const SizedBox(height: 24),
                Text(
                  'Red de Saberes y Sentires',
                  style: Theme.of(context).textTheme.headlineMedium,
                  textAlign: TextAlign.center,
                ),
                const SizedBox(height: 16),
                const Text(
                  'Este es el grafo de conocimiento generado a partir de los aportes. Representa las entidades y sus relaciones según los relatos de la comunidad.',
                  textAlign: TextAlign.center,
                ),
                const SizedBox(height: 32),
                Expanded(
                  child: _isLoading
                      ? const Center(
                          child: CircularProgressIndicator(
                            color: SentipensanteTheme.musgo,
                          ),
                        )
                      : _error != null
                          ? Center(
                              child: Text(
                                _error!,
                                style: const TextStyle(color: Colors.red),
                              ),
                            )
                          : _edges.isEmpty
                              ? const Center(
                                  child: Text(
                                      'No hay relaciones registradas aún.'),
                                )
                              : ListView.builder(
                                  itemCount: _edges.length,
                                  itemBuilder: (context, index) {
                                    final edge = _edges[index];
                                    return Card(
                                      margin: const EdgeInsets.symmetric(
                                          vertical: 8),
                                      shape: RoundedRectangleBorder(
                                        borderRadius: BorderRadius.circular(16),
                                      ),
                                      child: Padding(
                                        padding: const EdgeInsets.all(16.0),
                                        child: Row(
                                          children: [
                                            Expanded(
                                              child: Column(
                                                crossAxisAlignment:
                                                    CrossAxisAlignment.center,
                                                children: [
                                                  Icon(
                                                    _getIconForType(
                                                        edge['source_labels']),
                                                    color: SentipensanteTheme
                                                        .arcilla,
                                                  ),
                                                  const SizedBox(height: 8),
                                                  Text(
                                                    edge['source'],
                                                    textAlign: TextAlign.center,
                                                    style: const TextStyle(
                                                        fontWeight:
                                                            FontWeight.bold),
                                                  ),
                                                ],
                                              ),
                                            ),
                                            Expanded(
                                              child: Column(
                                                children: [
                                                  const Icon(
                                                    Icons.arrow_right_alt,
                                                    color: SentipensanteTheme
                                                        .hojaSeca,
                                                  ),
                                                  Text(
                                                    edge['type'],
                                                    style: TextStyle(
                                                      color: SentipensanteTheme
                                                          .tierraOscura,
                                                      fontStyle:
                                                          FontStyle.italic,
                                                      fontSize: 12,
                                                    ),
                                                    textAlign: TextAlign.center,
                                                  ),
                                                ],
                                              ),
                                            ),
                                            Expanded(
                                              child: Column(
                                                crossAxisAlignment:
                                                    CrossAxisAlignment.center,
                                                children: [
                                                  Icon(
                                                    _getIconForType(
                                                        edge['target_labels']),
                                                    color:
                                                        SentipensanteTheme.rio,
                                                  ),
                                                  const SizedBox(height: 8),
                                                  Text(
                                                    edge['target'],
                                                    textAlign: TextAlign.center,
                                                    style: const TextStyle(
                                                        fontWeight:
                                                            FontWeight.bold),
                                                  ),
                                                ],
                                              ),
                                            ),
                                          ],
                                        ),
                                      ),
                                    );
                                  },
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
