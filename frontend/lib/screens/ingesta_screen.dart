import 'package:flutter/material.dart';
import '../theme.dart';
import '../widgets/recording_button.dart';
import 'dart:async';
import 'package:http/http.dart' as http;
import 'dart:convert';

class IngestaScreen extends StatefulWidget {
  const IngestaScreen({super.key});

  @override
  State<IngestaScreen> createState() => _IngestaScreenState();
}

class _IngestaScreenState extends State<IngestaScreen> {
  final TextEditingController _textController = TextEditingController();
  String _privacyLevel = 'Anónimo';
  bool _isSubmitting = false;

  Future<void> _submitAporte() async {
    if (_textController.text.isEmpty) return;
    setState(() => _isSubmitting = true);

    try {
      // API call to the FastAPI Backend logic
      final response = await http.post(
        Uri.parse('http://127.0.0.1:8000/api/v1/aportes/ingest'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'text': _textController.text,
          'privacy_level': _privacyLevel,
          'ada_state_id': 1, // Assuming 1 means 'Provocación'
        }),
      );

      if (response.statusCode == 200) {
        // Show success, maybe navigate to Authority map
        if (mounted) {
          ScaffoldMessenger.of(context).showSnackBar(
            const SnackBar(
              content: Text('Aporte procesado exitosamente por Gemini y Neo4j'),
            ),
          );
          Navigator.pop(context);
        }
      } else {
        throw Exception('Server error: ${response.statusCode}');
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('Error al enviar: $e'),
            backgroundColor: Colors.red,
          ),
        );
      }
    } finally {
      setState(() => _isSubmitting = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Comparte tu Sentir'),
        backgroundColor: SentipensanteTheme.arcilla,
        foregroundColor: Colors.white,
      ),
      body: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 600),
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(32.0),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const Icon(
                  Icons.waves_rounded,
                  size: 64,
                  color: SentipensanteTheme.rio,
                ),
                const SizedBox(height: 24),
                Text(
                  'Elige tu nivel de protección',
                  style: Theme.of(context).textTheme.headlineMedium,
                  textAlign: TextAlign.center,
                ),
                const SizedBox(height: 16),
                SegmentedButton<String>(
                  segments: const [
                    ButtonSegment(
                      value: 'Anónimo',
                      label: Text('Anónimo'),
                      icon: Icon(Icons.visibility_off),
                    ),
                    ButtonSegment(
                      value: 'Seudónimo',
                      label: Text('Seudónimo'),
                      icon: Icon(Icons.masks),
                    ),
                    ButtonSegment(
                      value: 'Público',
                      label: Text('Público'),
                      icon: Icon(Icons.public),
                    ),
                  ],
                  selected: {_privacyLevel},
                  onSelectionChanged: (Set<String> newSelection) {
                    setState(() {
                      _privacyLevel = newSelection.first;
                    });
                  },
                ),
                const SizedBox(height: 32),

                // Text Input Zone
                Text(
                  'Escribe, o si prefieres, graba tu voz (Transcripción AI):',
                  style: Theme.of(context).textTheme.bodyLarge,
                ),
                const SizedBox(height: 16),
                TextField(
                  controller: _textController,
                  maxLines: 8,
                  decoration: InputDecoration(
                    hintText: 'Ej. Yo siento que el río solía...',
                    filled: true,
                    fillColor: Colors.white,
                    border: OutlineInputBorder(
                      borderRadius: BorderRadius.circular(16),
                      borderSide: BorderSide(
                        color:
                            SentipensanteTheme.arcilla.withValues(alpha: 0.5),
                      ),
                    ),
                    focusedBorder: OutlineInputBorder(
                      borderRadius: BorderRadius.circular(16),
                      borderSide: const BorderSide(
                        color: SentipensanteTheme.musgo,
                        width: 2,
                      ),
                    ),
                  ),
                ),
                const SizedBox(height: 32),

                // Audio Record Integration
                const RecordingZone(),
                const SizedBox(height: 32),

                // Submit Action
                ElevatedButton(
                  onPressed: _isSubmitting ? null : _submitAporte,
                  style: ElevatedButton.styleFrom(
                    backgroundColor: SentipensanteTheme.musgo,
                    padding: const EdgeInsets.symmetric(vertical: 20),
                  ),
                  child: _isSubmitting
                      ? const CircularProgressIndicator(color: Colors.white)
                      : const Text('Enviar a la Asamblea Digital'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
