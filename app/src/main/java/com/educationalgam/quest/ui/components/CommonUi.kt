package com.educationalgam.quest.ui.components

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.educationalgam.quest.ui.theme.*

@Composable
fun PastelBackground(content: @Composable BoxScope.() -> Unit) {
    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(
                Brush.verticalGradient(
                    listOf(SoftPinkBg, BlushBg, LavenderPastel.copy(alpha = 0.35f), SkyBluePastel.copy(alpha = 0.25f))
                )
            ),
        content = content
    )
}

@Composable
fun SparkCard(modifier: Modifier = Modifier, content: @Composable ColumnScope.() -> Unit) {
    Card(
        modifier = modifier.fillMaxWidth(),
        shape = RoundedCornerShape(24.dp),
        colors = CardDefaults.cardColors(containerColor = CardWhite),
        elevation = CardDefaults.cardElevation(defaultElevation = 4.dp)
    ) {
        Column(Modifier.padding(20.dp), content = content)
    }
}

@Composable
fun PastelButton(
    text: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    containerColor: Color = AccentPink,
    enabled: Boolean = true
) {
    Button(
        onClick = onClick,
        enabled = enabled,
        modifier = modifier.height(52.dp),
        shape = RoundedCornerShape(16.dp),
        colors = ButtonDefaults.buttonColors(containerColor = containerColor, contentColor = Color.White)
    ) {
        Text(text, fontWeight = FontWeight.Bold, fontSize = 16.sp)
    }
}

@Composable
fun SoftChip(text: String, color: Color = LavenderPastel) {
    Box(
        modifier = Modifier
            .clip(RoundedCornerShape(50))
            .background(color)
            .padding(horizontal = 12.dp, vertical = 6.dp)
    ) {
        Text(text, color = TextDark, fontSize = 13.sp, fontWeight = FontWeight.Medium)
    }
}

@Composable
fun ScoreBadge(score: Int) {
    SoftChip("⭐ $score pts", SoftYellow)
}

@Composable
fun LogoMonogramTile(
    monogram: String,
    primaryHex: String,
    secondaryHex: String,
    modifier: Modifier = Modifier,
    size: Int = 120
) {
    val primary = runCatching { Color(android.graphics.Color.parseColor(primaryHex)) }.getOrDefault(PinkPastel)
    val secondary = runCatching { Color(android.graphics.Color.parseColor(secondaryHex)) }.getOrDefault(LavenderPastel)
    Box(
        modifier = modifier
            .size(size.dp)
            .clip(RoundedCornerShape(24.dp))
            .background(Brush.linearGradient(listOf(primary, secondary)))
            .border(3.dp, Color.White.copy(alpha = 0.8f), RoundedCornerShape(24.dp)),
        contentAlignment = Alignment.Center
    ) {
        Text(
            monogram,
            color = TextDark,
            fontSize = (size / 3).sp,
            fontWeight = FontWeight.Black,
            textAlign = TextAlign.Center
        )
    }
}

@Composable
fun HintSkipBar(onHint: () -> Unit, onSkip: () -> Unit) {
    Row(
        Modifier.fillMaxWidth(),
        horizontalArrangement = Arrangement.SpaceEvenly
    ) {
        TextButton(onClick = onHint) {
            Text("💡 Hint (−5)", color = AccentPurple, fontWeight = FontWeight.SemiBold)
        }
        TextButton(onClick = onSkip) {
            Text("⏭️ Skip (−15)", color = TextMuted, fontWeight = FontWeight.SemiBold)
        }
    }
}

@Composable
fun TopBar(title: String, score: Int, onBack: (() -> Unit)? = null) {
    Row(
        Modifier.fillMaxWidth().padding(horizontal = 8.dp, vertical = 4.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        if (onBack != null) {
            TextButton(onClick = onBack) { Text("← Back", color = AccentPink, fontWeight = FontWeight.Bold) }
        }
        Text(title, style = MaterialTheme.typography.titleLarge, modifier = Modifier.weight(1f), textAlign = TextAlign.Center)
        ScoreBadge(score)
    }
}
