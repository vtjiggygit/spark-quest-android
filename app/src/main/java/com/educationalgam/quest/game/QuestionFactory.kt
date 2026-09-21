package com.educationalgam.quest.game

import com.educationalgam.quest.data.*
import kotlin.random.Random

sealed class PlayQuestion {
    abstract val hint: String
    data class TypeAnswer(val prompt: String, val expected: String, override val hint: String, val subtitle: String = "") : PlayQuestion()
    data class LogoGuess(val logo: Logo, override val hint: String) : PlayQuestion()
    data class MatchPairs(val pairs: List<Pair<String, String>>, override val hint: String) : PlayQuestion()
    data class Geometry(val prompt: String, val expected: String, override val hint: String, val shape: String) : PlayQuestion()
    data class Jigsaw(val size: Int, val emoji: String, override val hint: String) : PlayQuestion()
    data class TravelQ(val city: TravelCity, val prompt: String, val expected: String, override val hint: String) : PlayQuestion()
}

object QuestionFactory {
    fun forLevel(level: LevelDef, repo: AssetRepository, rng: Random = Random.Default): List<PlayQuestion> {
        val count = (level.payload["count"] as? Number)?.toInt() ?: 3
        val type = LevelType.from(level.type)
        return when (type) {
            LevelType.MATH -> List(count) {
                val topic = (level.payload["topic"] as? String) ?: "mixed"
                val q = MathGenerator.generate(topic, level.difficulty, rng)
                PlayQuestion.TypeAnswer(q.prompt, q.answer, q.hint, q.explanation)
            }
            LevelType.CAPITAL -> repo.capitals.shuffled(rng).take(count).map {
                PlayQuestion.TypeAnswer(
                    "What is the capital of ${it.state}?",
                    it.capital,
                    "It starts with '${it.capital.first()}'…",
                    "${it.capital} is the capital of ${it.state}."
                )
            }
            LevelType.USA_CITY -> repo.usaCities.shuffled(rng).take(count).map {
                PlayQuestion.TypeAnswer(
                    "Which state is ${it.name} in? (abbreviation OK, e.g. CA)",
                    it.state,
                    "Think about the region of the USA.",
                    "${it.name} is in ${it.state}."
                )
            }
            LevelType.WORLD_FACT -> repo.worldCities.shuffled(rng).take(count).map {
                PlayQuestion.TypeAnswer(
                    "Which city? ${it.fact}",
                    it.name,
                    "It's in ${it.country}.",
                    "${it.name}, ${it.country}: ${it.fact}"
                )
            }
            LevelType.TRAVEL -> {
                val n = (level.payload["count"] as? Number)?.toInt() ?: 2
                repo.travelCities.shuffled(rng).take(n).flatMap { city ->
                    listOf(
                        PlayQuestion.TravelQ(
                            city,
                            "What country is ${city.name} in?",
                            city.country,
                            "Nickname: ${city.nickname}"
                        ),
                        PlayQuestion.TypeAnswer(
                            "Name one landmark in ${city.name}: ${city.landmarks.joinToString(", ") { "•" }.take(3)}… (type any)",
                            city.landmarks.first(),
                            city.tip,
                            city.funFact
                        ).let { q ->
                            // Accept any landmark via special expected joined
                            PlayQuestion.TypeAnswer(
                                "Name a famous landmark in ${city.name}!",
                                city.landmarks.joinToString("|"),
                                "Hint: ${city.landmarks.first().take(3)}…",
                                city.funFact
                            )
                        }
                    )
                }
            }
            LevelType.LOGO -> repo.logos.shuffled(rng).take(count).map {
                PlayQuestion.LogoGuess(it, "Category: ${it.category}. Starts with '${it.name.first()}'.")
            }
            LevelType.GEOMETRY -> List(count) {
                val shapes = listOf(
                    Triple("triangle", "3", "Count the sides of a triangle."),
                    Triple("square", "4", "A square has equal sides."),
                    Triple("pentagon", "5", "Penta means five."),
                    Triple("hexagon", "6", "Hexa means six — like a honeycomb!"),
                    Triple("octagon", "8", "Stop signs are octagons."),
                    Triple("circle", "0", "A circle has no straight sides.")
                )
                val (shape, sides, hint) = shapes.random(rng)
                if (rng.nextBoolean()) {
                    PlayQuestion.Geometry("How many sides does a $shape have?", sides, hint, shape)
                } else {
                    val w = rng.nextInt(3, 10); val h = rng.nextInt(3, 10)
                    PlayQuestion.Geometry("Area of a rectangle ${w} by $h?", "${w * h}", "Multiply length × width.", "rectangle")
                }
            }
            LevelType.MATCH -> {
                val pairsCount = (level.payload["pairs"] as? Number)?.toInt() ?: 5
                val pairs = repo.capitals.shuffled(rng).take(pairsCount).map { it.state to it.capital }
                listOf(PlayQuestion.MatchPairs(pairs, "Tap a state, then its capital!"))
            }
            LevelType.JIGSAW -> {
                val grid = (level.payload["grid"] as? Number)?.toInt()?.coerceIn(3, 4) ?: 3
                val emoji = listOf("🌸", "🌟", "🦄", "🎀", "🌈", "🧁", "🐱", "🦋").random(rng)
                listOf(PlayQuestion.Jigsaw(grid, emoji, "Tap tiles next to the empty space to slide them!"))
            }
            LevelType.TICTACTOE_AI, LevelType.TICTACTOE_2P -> emptyList()
        }
    }

    fun checkAnswer(question: PlayQuestion, userInput: String): Boolean {
        return when (question) {
            is PlayQuestion.TypeAnswer -> {
                val expected = question.expected
                if (expected.contains("|")) {
                    expected.split("|").any { FuzzyMatch.isClose(userInput, it, 3) }
                } else {
                    FuzzyMatch.isClose(userInput, expected, if (expected.length > 10) 3 else 2)
                }
            }
            is PlayQuestion.LogoGuess -> FuzzyMatch.isClose(userInput, question.logo.name, 2)
            is PlayQuestion.Geometry -> FuzzyMatch.isClose(userInput, question.expected, 0)
            is PlayQuestion.TravelQ -> FuzzyMatch.isClose(userInput, question.expected, 2)
            else -> false
        }
    }
}
