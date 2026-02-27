import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';

class SentipensanteTheme {
  // Earthy and organic color palette
  static const Color tierraOscura = Color(0xFF3E2723);
  static const Color arcilla = Color(0xFF8D6E63);
  static const Color hojaSeca = Color(0xFFBCAAA4);
  static const Color musgo = Color(0xFF558B2F);
  static const Color rio = Color(0xFF00ACC1);
  static const Color niebla = Color(0xFFF5F5F6);

  static ThemeData get lightTheme {
    return ThemeData(
      useMaterial3: true,
      colorScheme: ColorScheme.fromSeed(
        seedColor: arcilla,
        primary: arcilla,
        secondary: musgo,
        tertiary: rio,
        surface: Colors.white,
        onSurface: tierraOscura,
      ),
      textTheme: TextTheme(
        displayLarge: GoogleFonts.outfit(
          fontSize: 32,
          fontWeight: FontWeight.bold,
          color: tierraOscura,
        ),
        headlineMedium: GoogleFonts.outfit(
          fontSize: 24,
          fontWeight: FontWeight.w600,
          color: arcilla,
        ),
        bodyLarge: GoogleFonts.inter(
          fontSize: 16,
          color: tierraOscura,
          height: 1.5,
        ),
        bodyMedium: GoogleFonts.inter(
          fontSize: 14,
          color: tierraOscura.withValues(alpha: 0.8),
        ),
      ),
      elevatedButtonTheme: ElevatedButtonThemeData(
        style: ElevatedButton.styleFrom(
          backgroundColor: arcilla,
          foregroundColor: Colors.white,
          textStyle: GoogleFonts.outfit(fontWeight: FontWeight.w600),
          padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 12),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(16),
          ),
        ),
      ),
      cardTheme: const CardThemeData(
        color: Colors.white,
        elevation: 2,
        shadowColor:
            Color.fromRGBO(141, 110, 99, 0.2), // arcilla.withValues(alpha: 0.2)
        shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.all(Radius.circular(16))),
      ),
    );
  }
}
