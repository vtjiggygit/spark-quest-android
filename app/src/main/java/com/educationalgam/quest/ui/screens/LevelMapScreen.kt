package com.educationalgam.quest.ui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.educationalgam.quest.data.LevelDef
import com.educationalgam.quest.data.PlayerProgress
import com.educationalgam.quest.ui.components.PastelBackground
import com.educationalgam.quest.ui.components.TopBar
import com.educationalgam.quest.ui.theme.*

@Composable
fun LevelMapScreen(
    levels: List<LevelDef>,
    progress: PlayerProgress,
    onBack: () -> Unit,
    onSelect: (Int) -> Unit
) {
    val maxUnlocked = (progress.completedLevels.maxOrNull() ?: 0) + 1
    PastelBackground {
        Column(Modifier.fillMaxSize()) {
            TopBar("Level Map", progress.score, onBack)
            LazyVerticalGrid(
                columns = GridCells.Fixed(3),
                contentPadding = PaddingValues(16.dp),
                horizontalArrangement = Arrangement.spacedBy(10.dp),
                verticalArrangement = Arrangement.spacedBy(10.dp),
                modifier = Modifier.fillMaxSize()
            ) {
                items(levels) { level ->
                    val done = level.id in progress.completedLevels
                    val unlocked = level.id <= maxUnlocked || level.id == 1
                    val bg = when {
                        done -> MintPastel
                        unlocked -> PinkPastel
                        else -> Color(0xFFE8E0EC)
                    }
                    Column(
                        modifier = Modifier
                            .clip(RoundedCornerShape(18.dp))
                            .background(bg)
                            .clickable(enabled = unlocked) { onSelect(level.id) }
                            .padding(10.dp)
                            .height(100.dp),
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.Center
                    ) {
                        Box(
                            Modifier.size(36.dp).clip(CircleShape).background(Color.White.copy(0.7f)),
                            contentAlignment = Alignment.Center
                        ) {
                            Text(
                                if (done) "★" else "${level.id}",
                                fontWeight = FontWeight.Bold,
                                color = TextDark
                            )
                        }
                        Spacer(Modifier.height(6.dp))
                        Text(
                            level.title,
                            fontSize = 11.sp,
                            textAlign = TextAlign.Center,
                            maxLines = 2,
                            overflow = TextOverflow.Ellipsis,
                            color = if (unlocked) TextDark else TextMuted
                        )
                    }
                }
            }
        }
    }
}
