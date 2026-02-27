import 'package:flutter/material.dart';
import '../theme.dart';
import 'dart:async';

class RecordingZone extends StatefulWidget {
  const RecordingZone({super.key});

  @override
  State<RecordingZone> createState() => _RecordingZoneState();
}

class _RecordingZoneState extends State<RecordingZone> {
  bool _isRecording = false;
  int _recordDuration = 0;
  Timer? _timer;

  void _startTimer() {
    _timer = Timer.periodic(const Duration(seconds: 1), (Timer t) {
      if (mounted) {
        setState(() => _recordDuration++);
      }
    });
  }

  void _stopTimer() {
    _timer?.cancel();
    _timer = null;
  }

  String _formatDuration(int seconds) {
    int minutes = (seconds / 60).truncate();
    int remainingSeconds = seconds % 60;
    return '${minutes.toString().padLeft(2, '0')}:${remainingSeconds.toString().padLeft(2, '0')}';
  }

  @override
  void dispose() {
    _stopTimer();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(24),
      decoration: BoxDecoration(
        color: _isRecording
            ? SentipensanteTheme.arcilla.withValues(alpha: 0.1)
            : Colors.white,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(
          color: _isRecording
              ? SentipensanteTheme.rio
              : SentipensanteTheme.hojaSeca,
        ),
      ),
      child: Column(
        children: [
          Icon(
            _isRecording ? Icons.mic : Icons.mic_none,
            size: 48,
            color: _isRecording
                ? SentipensanteTheme.rio
                : SentipensanteTheme.arcilla,
          ),
          const SizedBox(height: 16),
          Text(
            _isRecording
                ? 'Escuchando tu sentir...'
                : 'Presiona para hablar con voz',
            style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                  fontWeight:
                      _isRecording ? FontWeight.bold : FontWeight.normal,
                  color: _isRecording
                      ? SentipensanteTheme.rio
                      : SentipensanteTheme.tierraOscura,
                ),
          ),
          if (_isRecording) ...[
            const SizedBox(height: 8),
            Text(
              _formatDuration(_recordDuration),
              style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                    color: SentipensanteTheme.rio,
                  ),
            ),
          ],
          const SizedBox(height: 16),
          ElevatedButton.icon(
            onPressed: () {
              setState(() {
                if (_isRecording) {
                  _isRecording = false;
                  _stopTimer();
                  // In reality: Trigger logic to stop recording, get byte array,
                  // send to Gemini Multimodal Audio to Text via backend.
                } else {
                  _isRecording = true;
                  _recordDuration = 0;
                  _startTimer();
                }
              });
            },
            icon: Icon(_isRecording ? Icons.stop : Icons.fiber_manual_record),
            label: Text(_isRecording ? 'Detener' : 'Grabar Voz'),
            style: ElevatedButton.styleFrom(
              backgroundColor: _isRecording
                  ? SentipensanteTheme.hojaSeca
                  : SentipensanteTheme.arcilla,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(30),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
