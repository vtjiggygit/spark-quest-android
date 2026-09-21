package com.educationalgam.quest.ui.screens

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.educationalgam.quest.ui.components.PastelBackground
import com.educationalgam.quest.ui.components.PastelButton
import com.educationalgam.quest.ui.components.SparkCard
import com.educationalgam.quest.ui.theme.AccentPink
import com.educationalgam.quest.ui.theme.TextMuted

@Composable
fun WelcomeScreen(onNameSaved: (String) -> Unit) {
    var name by remember { mutableStateOf("") }
    PastelBackground {
        Column(
            Modifier.fillMaxSize().padding(24.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.Center
        ) {
            Text("✨", fontSize = 64.sp)
            Text("Spark Quest", style = MaterialTheme.typography.displayLarge, color = AccentPink)
            Text(
                "An adventure of math, maps & mysteries!",
                color = TextMuted,
                textAlign = TextAlign.Center,
                modifier = Modifier.padding(top = 8.dp, bottom = 28.dp)
            )
            SparkCard {
                Text("What's your name, explorer?", fontWeight = FontWeight.SemiBold, fontSize = 18.sp)
                Spacer(Modifier.height(12.dp))
                OutlinedTextField(
                    value = name,
                    onValueChange = { name = it.take(20) },
                    singleLine = true,
                    placeholder = { Text("Type your name") },
                    shape = RoundedCornerShape(16.dp),
                    modifier = Modifier.fillMaxWidth(),
                    keyboardOptions = KeyboardOptions(imeAction = ImeAction.Done),
                    keyboardActions = KeyboardActions(onDone = {
                        if (name.isNotBlank()) onNameSaved(name.trim())
                    })
                )
                Spacer(Modifier.height(16.dp))
                PastelButton(
                    text = "Let's Go! 🚀",
                    onClick = { if (name.isNotBlank()) onNameSaved(name.trim()) },
                    modifier = Modifier.fillMaxWidth(),
                    enabled = name.isNotBlank()
                )
            }
        }
    }
}
