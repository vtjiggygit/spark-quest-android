package com.educationalgam.quest.ui.theme

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable

private val LightPastelScheme = lightColorScheme(
    primary = AccentPink,
    onPrimary = CardWhite,
    secondary = AccentPurple,
    onSecondary = CardWhite,
    tertiary = AccentBlue,
    background = BlushBg,
    onBackground = TextDark,
    surface = CardWhite,
    onSurface = TextDark,
    surfaceVariant = SoftPinkBg,
    onSurfaceVariant = TextMuted,
    primaryContainer = PinkPastel,
    secondaryContainer = LavenderPastel,
    tertiaryContainer = SkyBluePastel,
    error = WarmCoral,
    errorContainer = PeachPastel
)

@Composable
fun SparkQuestTheme(content: @Composable () -> Unit) {
    MaterialTheme(
        colorScheme = LightPastelScheme,
        typography = Typography,
        content = content
    )
}
