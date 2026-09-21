package com.educationalgam.quest.ui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.educationalgam.quest.data.*
import com.educationalgam.quest.game.*
import com.educationalgam.quest.ui.components.*
import com.educationalgam.quest.ui.theme.*
import kotlinx.coroutines.launch
import androidx.compose.runtime.rememberCoroutineScope

@Composable
fun PlayScreen(
    level: LevelDef,
    repo: AssetRepository,
    score: Int,
    onBack: () -> Unit,
    onHint: suspend () -> Unit,
    onSkip: suspend () -> Unit,
    onComplete: (pointsEarned: Int) -> Unit
) {
    val type = LevelType.from(level.type)
    when (type) {
        LevelType.TICTACTOE_AI -> TicTacToeScreen(score, vsAi = true, onBack = onBack, onWin = { onComplete(level.points) })
        LevelType.TICTACTOE_2P -> TicTacToeScreen(score, vsAi = false, onBack = onBack, onWin = { onComplete(level.points) })
        LevelType.MATCH -> MatchPlay(level, repo, score, onBack, onHint, onSkip, onComplete)
        LevelType.JIGSAW -> JigsawPlay(level, repo, score, onBack, onHint, onSkip, onComplete)
        else -> QuestionPlay(level, repo, score, onBack, onHint, onSkip, onComplete)
    }
}

@Composable
private fun QuestionPlay(
    level: LevelDef,
    repo: AssetRepository,
    score: Int,
    onBack: () -> Unit,
    onHint: suspend () -> Unit,
    onSkip: suspend () -> Unit,
    onComplete: (Int) -> Unit
) {
    val questions = remember(level.id) { QuestionFactory.forLevel(level, repo) }
    var index by remember { mutableIntStateOf(0) }
    var answer by remember { mutableStateOf("") }
    var feedback by remember { mutableStateOf<String?>(null) }
    var showHint by remember { mutableStateOf(false) }
    var earned by remember { mutableIntStateOf(0) }
    val q = questions.getOrNull(index)

    PastelBackground {
        Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(16.dp)) {
            TopBar(level.title, score + earned, onBack)
            LinearProgressIndicator(
                progress = { if (questions.isEmpty()) 1f else (index.toFloat() / questions.size) },
                modifier = Modifier.fillMaxWidth().padding(vertical = 8.dp).height(8.dp).clip(RoundedCornerShape(4.dp)),
                color = AccentPink,
                trackColor = LavenderPastel
            )
            if (q == null) {
                SparkCard {
                    Text("You did it! 🎉", fontWeight = FontWeight.Bold, fontSize = 22.sp)
                    Text("Earned $earned points on this level.")
                    Spacer(Modifier.height(12.dp))
                    PastelButton("Continue", { onComplete(earned) }, Modifier.fillMaxWidth())
                }
                return@Column
            }
            SparkCard {
                Text("Question ${index + 1} of ${questions.size}", color = TextMuted, fontSize = 13.sp)
                Spacer(Modifier.height(8.dp))
                when (q) {
                    is PlayQuestion.LogoGuess -> {
                        Text("Which brand is this?", fontWeight = FontWeight.Bold, fontSize = 18.sp)
                        Spacer(Modifier.height(16.dp))
                        Box(Modifier.fillMaxWidth(), contentAlignment = Alignment.Center) {
                            LogoMonogramTile(q.logo.monogram, q.logo.primaryColor, q.logo.secondaryColor, size = 140)
                        }
                        Text("Category: ${q.logo.category}", color = TextMuted, modifier = Modifier.padding(top = 8.dp))
                    }
                    is PlayQuestion.Geometry -> {
                        Text(shapeEmoji(q.shape), fontSize = 48.sp, modifier = Modifier.fillMaxWidth(), textAlign = TextAlign.Center)
                        Text(q.prompt, fontWeight = FontWeight.Bold, fontSize = 18.sp)
                    }
                    is PlayQuestion.TravelQ -> {
                        Text("✈️ ${q.city.name}", fontWeight = FontWeight.Bold, fontSize = 20.sp, color = AccentPurple)
                        Text(q.city.nickname, color = TextMuted)
                        Spacer(Modifier.height(8.dp))
                        Text(q.prompt, fontWeight = FontWeight.SemiBold, fontSize = 17.sp)
                    }
                    is PlayQuestion.TypeAnswer -> {
                        Text(q.prompt, fontWeight = FontWeight.Bold, fontSize = 18.sp)
                    }
                    else -> Text("Let's play!", fontWeight = FontWeight.Bold)
                }
                Spacer(Modifier.height(16.dp))
                OutlinedTextField(
                    value = answer,
                    onValueChange = { answer = it; feedback = null },
                    singleLine = true,
                    placeholder = { Text("Type your answer") },
                    shape = RoundedCornerShape(16.dp),
                    modifier = Modifier.fillMaxWidth(),
                    keyboardOptions = KeyboardOptions(imeAction = ImeAction.Done),
                    keyboardActions = KeyboardActions(onDone = {
                        checkQ(q, answer, level, { c, msg, pts ->
                            feedback = msg
                            if (c) { earned += pts; answer = ""; showHint = false
                                if (index + 1 >= questions.size) { /* stay to show complete */ index = questions.size }
                                else index++
                            }
                        })
                    })
                )
                if (showHint) {
                    Text("💡 ${q.hint}", color = AccentPurple, modifier = Modifier.padding(top = 8.dp))
                }
                feedback?.let {
                    Text(it, color = if (it.startsWith("Nice") || it.startsWith("Yes") || it.startsWith("Correct")) SuccessGreen else WarmCoral,
                        fontWeight = FontWeight.SemiBold, modifier = Modifier.padding(top = 8.dp))
                }
                Spacer(Modifier.height(12.dp))
                PastelButton("Check Answer ✓", {
                    checkQ(q, answer, level, { c, msg, pts ->
                        feedback = msg
                        if (c) {
                            earned += pts
                            answer = ""
                            showHint = false
                            feedback = null
                            if (index + 1 >= questions.size) index = questions.size else index++
                        }
                    })
                }, Modifier.fillMaxWidth())
            }
            val scope = rememberCoroutineScope()
            HintSkipBar(
                onHint = {
                    showHint = true
                    scope.launch { onHint() }
                },
                onSkip = {
                    scope.launch { onSkip() }
                    answer = ""
                    showHint = false
                    feedback = "That's okay — every explorer skips sometimes! 💕"
                    if (index + 1 >= questions.size) index = questions.size else index++
                }
            )
        }
    }
}

private fun checkQ(
    q: PlayQuestion,
    answer: String,
    level: LevelDef,
    result: (correct: Boolean, message: String, pts: Int) -> Unit
) {
    val ok = QuestionFactory.checkAnswer(q, answer)
    if (ok) result(true, "Nice work! 🌟", level.points / 3 + 5)
    else result(false, "Not quite — try again! You've got this 💪", 0)
}

private fun shapeEmoji(shape: String) = when (shape) {
    "triangle" -> "🔺"
    "square" -> "⬛"
    "pentagon" -> "⬠"
    "hexagon" -> "⬡"
    "octagon" -> "🛑"
    "circle" -> "⚪"
    else -> "▭"
}

@Composable
private fun MatchPlay(
    level: LevelDef,
    repo: AssetRepository,
    score: Int,
    onBack: () -> Unit,
    onHint: suspend () -> Unit,
    onSkip: suspend () -> Unit,
    onComplete: (Int) -> Unit
) {
    val q = remember { QuestionFactory.forLevel(level, repo).filterIsInstance<PlayQuestion.MatchPairs>().first() }
    val left = remember { q.pairs.map { it.first }.shuffled() }
    val right = remember { q.pairs.map { it.second }.shuffled() }
    var selectedLeft by remember { mutableStateOf<String?>(null) }
    var matched by remember { mutableStateOf(setOf<String>()) }
    var message by remember { mutableStateOf("Tap a state, then its capital!") }

    PastelBackground {
        Column(Modifier.fillMaxSize().padding(16.dp)) {
            TopBar(level.title, score, onBack)
            Text(message, color = TextMuted, modifier = Modifier.padding(8.dp))
            Row(Modifier.fillMaxWidth().weight(1f)) {
                Column(Modifier.weight(1f).verticalScroll(rememberScrollState())) {
                    left.forEach { s ->
                        val done = s in matched
                        MatchTile(s, done, selectedLeft == s, MintPastel) {
                            if (!done) selectedLeft = s
                        }
                    }
                }
                Spacer(Modifier.width(8.dp))
                Column(Modifier.weight(1f).verticalScroll(rememberScrollState())) {
                    right.forEach { c ->
                        val pair = q.pairs.firstOrNull { it.second == c }
                        val done = pair?.first in matched
                        MatchTile(c, done, false, SkyBluePastel) {
                            val sel = selectedLeft
                            if (sel != null && pair != null) {
                                if (pair.first == sel) {
                                    matched = matched + sel
                                    message = "Match! ✨"
                                    selectedLeft = null
                                } else {
                                    message = "Not a match — try again!"
                                    selectedLeft = null
                                }
                            }
                        }
                    }
                }
            }
            if (matched.size == q.pairs.size) {
                PastelButton("Level Complete! 🎉", { onComplete(level.points) }, Modifier.fillMaxWidth())
            }
            val scope = rememberCoroutineScope()
            HintSkipBar(
                onHint = { message = q.hint; scope.launch { onHint() } },
                onSkip = { scope.launch { onSkip() }; onComplete(0) }
            )
        }
    }
}

@Composable
private fun MatchTile(text: String, done: Boolean, selected: Boolean, color: Color, onClick: () -> Unit) {
    Box(
        Modifier
            .fillMaxWidth()
            .padding(vertical = 4.dp)
            .clip(RoundedCornerShape(12.dp))
            .background(if (done) SuccessGreen.copy(0.5f) else if (selected) AccentPink.copy(0.5f) else color)
            .border(if (selected) 2.dp else 0.dp, AccentPink, RoundedCornerShape(12.dp))
            .clickable(enabled = !done, onClick = onClick)
            .padding(12.dp)
    ) {
        Text(text, fontWeight = FontWeight.Medium, fontSize = 13.sp, textAlign = TextAlign.Center, modifier = Modifier.fillMaxWidth())
    }
}

@Composable
private fun JigsawPlay(
    level: LevelDef,
    repo: AssetRepository,
    score: Int,
    onBack: () -> Unit,
    onHint: suspend () -> Unit,
    onSkip: suspend () -> Unit,
    onComplete: (Int) -> Unit
) {
    val q = remember { QuestionFactory.forLevel(level, repo).filterIsInstance<PlayQuestion.Jigsaw>().first() }
    val n = q.size
    val solved = remember { (0 until n * n).toList() }
    var tiles by remember {
        val board = solved.toMutableList()
        repeat(80) {
            val empty = board.indexOf(n * n - 1)
            val r = empty / n; val c = empty % n
            val opts = listOfNotNull(
                if (r > 0) empty - n else null,
                if (r < n - 1) empty + n else null,
                if (c > 0) empty - 1 else null,
                if (c < n - 1) empty + 1 else null
            )
            if (opts.isNotEmpty()) {
                val swap = opts.random()
                val tmp = board[empty]; board[empty] = board[swap]; board[swap] = tmp
            }
        }
        mutableStateOf(board.toList())
    }

    fun slide(idx: Int) {
        val empty = tiles.indexOf(n * n - 1)
        val r1 = idx / n; val c1 = idx % n
        val r2 = empty / n; val c2 = empty % n
        if ((r1 == r2 && kotlin.math.abs(c1 - c2) == 1) || (c1 == c2 && kotlin.math.abs(r1 - r2) == 1)) {
            val m = tiles.toMutableList()
            val tmp = m[idx]; m[idx] = m[empty]; m[empty] = tmp
            tiles = m
        }
    }

    PastelBackground {
        Column(Modifier.fillMaxSize().padding(16.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            TopBar(level.title, score, onBack)
            Text("Slide the tiles to make a pretty pattern! ${q.emoji}", color = TextMuted)
            Spacer(Modifier.height(12.dp))
            Column {
                for (r in 0 until n) {
                    Row {
                        for (c in 0 until n) {
                            val idx = r * n + c
                            val v = tiles[idx]
                            val isEmpty = v == n * n - 1
                            Box(
                                Modifier
                                    .size(72.dp)
                                    .padding(3.dp)
                                    .clip(RoundedCornerShape(12.dp))
                                    .background(if (isEmpty) Color.Transparent else listOf(PinkPastel, LavenderPastel, SkyBluePastel, SoftYellow, MintPastel, PeachPastel)[v % 6])
                                    .clickable { slide(idx) },
                                contentAlignment = Alignment.Center
                            ) {
                                if (!isEmpty) Text(q.emoji, fontSize = 22.sp)
                            }
                        }
                    }
                }
            }
            Spacer(Modifier.height(16.dp))
            if (tiles == solved) {
                Text("Puzzle solved! 🌈", fontWeight = FontWeight.Bold, color = SuccessGreen)
                PastelButton("Collect Stars!", { onComplete(level.points) }, Modifier.fillMaxWidth().padding(top = 8.dp))
            }
            val scope = rememberCoroutineScope()
            HintSkipBar(onHint = { scope.launch { onHint() } }, onSkip = { scope.launch { onSkip() }; onComplete(0) })
        }
    }
}

@Composable
fun TicTacToeScreen(
    score: Int,
    vsAi: Boolean,
    onBack: () -> Unit,
    onWin: () -> Unit
) {
    val game = remember { TicTacToeGame() }
    var boardTick by remember { mutableIntStateOf(0) }
    var status by remember { mutableStateOf(if (vsAi) "You are ✖️ — tap a square!" else "Player ✖️ goes first!") }
    var finished by remember { mutableStateOf(false) }

    fun refreshStatus() {
        when (game.winner()) {
            TttResult.X_WIN -> { status = if (vsAi) "You win! 🎉" else "Player ✖️ wins!"; finished = true }
            TttResult.O_WIN -> { status = if (vsAi) "Spark AI wins — rematch?" else "Player ⭕ wins!"; finished = true }
            TttResult.DRAW -> { status = "It's a draw! 🤝"; finished = true }
            TttResult.ONGOING -> status = if (game.current == Cell.X) "✖️ turn" else "⭕ turn"
        }
        boardTick++
    }

    PastelBackground {
        Column(Modifier.fillMaxSize().padding(16.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            TopBar(if (vsAi) "Tic-Tac-Toe AI" else "Tic-Tac-Toe 2P", score, onBack)
            Text(status, fontWeight = FontWeight.SemiBold, fontSize = 18.sp, modifier = Modifier.padding(12.dp))
            key(boardTick) {
                Column {
                    for (r in 0..2) {
                        Row {
                            for (c in 0..2) {
                                val cell = game.board[r][c]
                                Box(
                                    Modifier
                                        .size(96.dp)
                                        .padding(4.dp)
                                        .clip(RoundedCornerShape(16.dp))
                                        .background(CardWhite)
                                        .border(2.dp, LavenderPastel, RoundedCornerShape(16.dp))
                                        .clickable(enabled = !finished && cell == Cell.EMPTY) {
                                            if (game.place(r, c)) {
                                                refreshStatus()
                                                if (vsAi && game.winner() == TttResult.ONGOING) {
                                                    game.aiMove()
                                                    refreshStatus()
                                                }
                                            }
                                        },
                                    contentAlignment = Alignment.Center
                                ) {
                                    Text(
                                        when (cell) {
                                            Cell.X -> "✖️"
                                            Cell.O -> "⭕"
                                            Cell.EMPTY -> ""
                                        },
                                        fontSize = 36.sp
                                    )
                                }
                            }
                        }
                    }
                }
            }
            Spacer(Modifier.height(20.dp))
            if (finished) {
                if (game.winner() == TttResult.X_WIN || (!vsAi && game.winner() != TttResult.ONGOING)) {
                    PastelButton("Collect Points!", onWin, Modifier.fillMaxWidth())
                }
                PastelButton("Play Again", {
                    game.reset(); finished = false; refreshStatus()
                }, Modifier.fillMaxWidth().padding(top = 8.dp), containerColor = AccentPurple)
            }
        }
    }
}
