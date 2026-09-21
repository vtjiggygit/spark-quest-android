package com.educationalgam.quest.ui.screens

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.educationalgam.quest.data.PlayerProgress
import com.educationalgam.quest.ui.components.*
import com.educationalgam.quest.ui.theme.*

@Composable
fun HomeScreen(
    progress: PlayerProgress,
    totalLevels: Int,
    onPlay: () -> Unit,
    onLevels: () -> Unit,
    onTtt: () -> Unit,
    onTtt2p: () -> Unit
) {
    PastelBackground {
        Column(
            Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(20.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Text("✨ Spark Quest", style = MaterialTheme.typography.headlineLarge, color = AccentPink)
            Spacer(Modifier.height(8.dp))
            Text(
                "Hi ${progress.playerName}! Ready for an adventure?",
                fontSize = 18.sp,
                fontWeight = FontWeight.Medium,
                color = TextDark
            )
            Spacer(Modifier.height(16.dp))
            SparkCard {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                    SoftChip("⭐ ${progress.score} pts", SoftYellow)
                    SoftChip("✅ ${progress.completedLevels.size}/$totalLevels", MintPastel)
                    SoftChip("📍 Level ${progress.currentLevelId}", SkyBluePastel)
                }
            }
            Spacer(Modifier.height(20.dp))
            PastelButton("Continue Adventure ▶", onPlay, Modifier.fillMaxWidth())
            Spacer(Modifier.height(12.dp))
            PastelButton("Level Map 🗺️", onLevels, Modifier.fillMaxWidth(), containerColor = AccentPurple)
            Spacer(Modifier.height(12.dp))
            PastelButton("Tic-Tac-Toe vs Spark AI 🤖", onTtt, Modifier.fillMaxWidth(), containerColor = AccentBlue)
            Spacer(Modifier.height(12.dp))
            PastelButton("Tic-Tac-Toe 2 Players 👯", onTtt2p, Modifier.fillMaxWidth(), containerColor = AccentGold.copy(alpha = 0.9f))
            Spacer(Modifier.height(24.dp))
            SparkCard {
                Text("Today's Mix", fontWeight = FontWeight.Bold, fontSize = 18.sp)
                Spacer(Modifier.height(8.dp))
                Text("🔢 Math  •  🏛️ Capitals  •  🏷️ Logos\n🌍 Cities  •  ✈️ Travel  •  🧩 Puzzles", color = TextMuted, lineHeight = 22.sp)
            }
        }
    }
}
