#region imports

from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, DefaultOnToggle, OptionCounter

from schema import Schema, Optional

from worlds.pokemon_rb.options import TrapWeight
from .gameControl.enums import (
    ZumaDeluxeBoards,
    ZumaDeluxeStages,
)

#endregion

#region Goal Setup

class GameMode(Choice):
    """
    Choose the game mode where you will be playing.
    Adventure: Enables Adventure mode.
    Gauntlet: Enables Gauntlet mode both Survival and Practice.
    Explorer: Play Both Modes.
    """
    display_name = "Game Mode"
    option_adventure = 0
    option_gauntlet = 1
    option_explorer = 2
    default = option_adventure


class Goal(Choice):
    """
    Choose the Level to complete for your Goal
    Space: Beat the level Space
    Random: picks a random lvl of the list
    """

    display_name = "Goal"
    option_space = 0
    option_random_level = 1
    #option_Sun = 2

    default = option_random_level

class GoalMode(Choice):
    """"
    When the exploration Mode is played, picks to what mode will be the goal level assigned.

    When picking option both:
    space Goal,  allows the player to goal by beating either version.
    random, will pick a random level for each mode,

    random One will select one of the modes to have the goal

    """
    display_name = "Goal Level Mode"
    option_adventure = 0
    option_gauntlet = 1
    option_both = 2
    option_random_one = -1
    default = option_random_one


class SunIdol(Range):
    """
    The amount of Sun Idols that will be Scattered around the multiworld.

    Will be cap depending on the amount of final checks.
    Max around adventure ~100~
    Max around gauntlet ~200~
    """
    display_name = "Sun Idols"
    range_start = 10
    range_end = 250
    default = 50

class SunIdolRequired(Range):
    """
    Percentage of Sun Idols to be able to goal the easiest way.

    At this amount of Sun idols:
    Space will have the vanilla requirement in adventure.
    Gauntlet will goal at the first level of goal difficulty

    If you are below this percentage of Sun Idols to the total amount, your goal level will be more difficult.
    Explained more in unlock.
    """
    display_name = "Required Sun Idols"
    range_start = 1
    range_end = 100
    default = 75

class SunIdolUnlock(Range):
    """
    The percentage of minimum Sun Idols required to goal by beating the goal area.

    When the amount of Sun Idols is between the minimum and the required, goal will available but harder depending on the required amount still missing.

    If the goal is on an Adventure area, the points requirement is increased by 2000 times the difference of your current idol count and this number on the area.
    If the goal is on a Gauntlet area, you will need to clear a number of additional levels for the difference of your current idol count and this number.
    This may bring you above your difficulty selection should it exceed 7.

    Max will be one less than the amount of Sun Idols.
    """

    display_name = "Sun Idols for Goal Unlock"
    range_start = 0
    range_end = 99
    default = 50

#endregion

#region Logic and Locations

class Difficulty(Choice):
    """
    Select the logic Difficulty.
    Easy: each harder difficulty or temple, requires 2 extra scoring item.
    Medium:  each harder difficulty or temple, requires 1 extra scoring item.
    Hard: only the hardest difficulty and temple, requires 1 scoring item.
    Careless: the logic will only check if the stage is playable.

    Difficulty is used for in logic checks, if a stage is unlocked it can be check out of logic.

    Ace-Time checks have their own logic, similar to the difficulty but prioritizing combos, chains and coins over gaps.

    """

    display_name = "Logic Difficulty"

    option_easy = 1
    option_medium = 2
    option_hard = 3
    option_careless = 3
    default = option_medium

### Not enable
class PointSanity(DefaultOnToggle):
    """
    Add the points items per level to the item pool
    """
    display_name = "Points Sanity"

### Not Enable
class TrickShotsLocation(DefaultOnToggle):
    """
    enable the locations for the different actions
    """
    display_name = "Trick Shots"



class Coins(Range):
    """
    The target amount of Coins to get per Section to send the location.
    """
    display_name = "Coins per Section"
    range_start = 1
    range_end = 20
    default = 7

class Gaps(Range):
    """
    The target amount of Gap-Shots to get per Section to send the location.
    """
    display_name = "Gaps per Section"
    range_start = 1
    range_end = 30
    default = 7

class Combo(Range):
    """
    The target amount of Combos to get per Section to send the location.
    """
    display_name = "Combos per Section"
    range_start = 1
    range_end = 40
    default = 14

class MaxCombo(Range):
    """
    The target amount of Combos made with a single shot per Section to send the location.

    The game decides what really breaks a combo.
    """
    display_name = "Max Combo per Section"
    range_start = 2
    range_end = 10
    default = 3

class Chain(Range):
    """
    The target amount of Chained-Shots made in a row per Section to send the location.
    """
    display_name = "Chain length per Section"
    range_start = 5
    range_end = 15
    default = 6


class AceTime(Toggle):
    """
    Adds obtaining the Ace-Time bonus points of each level as locations.

    """
    display_name = "Ace-Time"

#endregion

#region gauntlet options

class GauntletLevels(OptionCounter):
    """
    Determines which Boards from Gauntlet can be considered for inclusion in the multiworld.

    Set any Level you don't want to 0 or remove it from the list.

    A minimum of 5 Levels must be selected to play.

    If space is selected as goal but not as a level, it will have no other locations but goaling.
    """
    display_name = " Gauntlet Level Selection"
    #supports_weighting = True
    min = 0
    valid_keys = {level.value for level in list(ZumaDeluxeBoards)[:-1]}
    # all keys must be present and values must be integers >= 0
    schema = Schema({Optional(level.value): int for level in list(ZumaDeluxeBoards)[:-1]})

    #5,12,19 are double
    default = {valid_key: 5 for valid_key in valid_keys}

class GauntletLevelAmount(Range):
    """
    Determines how many levels will be picked from your level selection to include in the multiworld.
    """
    display_name = "Gauntlet Levels Amount"
    range_start = 5
    range_end = 22
    default = 12

class GauntletDifficulty(Choice):
    """
    Determines the Goal difficulty for the Gauntlet.
    Each lower difficulty will be a location.
    """

    display_name = "Gauntlet Max Difficulty"

    option_eagle = 1
    option_jaguar = 2
    option_sun_god = 3
    default = option_jaguar

#endregion

#region Adventure Options

class AdventureLevels(OptionCounter):
    """
    Determines which stages from Adventure Mode can be considered for inclusion in the multiworld.

    Set any Level you don't want to 0 or remove it from the list.

    A minimum of 4 Levels must be selected to play.
    """
    min = 0
    display_name = "Adventure Level Selection"
    valid_keys = {level.value for level in list(ZumaDeluxeStages)[:-1]}
    schema = Schema({Optional(level.value): int for level in list(ZumaDeluxeStages)[:-1]})

    default = {
        "Stage 1 - Temple of Zukulkan 1": 6,
        "Stage 2 - Temple of Zukulkan 2": 6,
        "Stage 3 - Temple of Zukulkan 3": 6,
        "Stage 4 - Quetzal Quatl 1": 4,
        "Stage 5 - Quetzal Quatl 2": 4,
        "Stage 6 - Quetzal Quatl 3": 4,
        "Stage 7 - Popo Poyolli 1": 3,
        "Stage 8 - Popo Poyolli 2": 3,
        "Stage 9 - Popo Poyolli 3": 3,
        "Stage 10 - Secret Shrine Of Zuma 1": 2,
        "Stage 11 - Secret Shrine Of Zuma 2": 2,
        "Stage 12 - Secret Shrine Of Zuma 3" : 2,
    }


class AdventureLevelAmount(Range):
    """
    Determines how many levels will be picked from your selection of levels to include in the multiworld.
    """
    display_name = "Adventure Levels Amount"
    range_start = 3
    range_end = 12
    default = 9

#endregion

#region items of all type

class MaximumStartingLives(Range):
    """
    Pick Number of extra lives you will start a new run with when you get all the items.

    """
    display_name = "Maximum Starting Lives"
    range_start = 0
    range_end = 10
    default = 3

class WeighOfItems(OptionCounter):
    """
    Choose the weigh of the type of filler that gets generated in the pool of filler items.
    ValidOnes:
    Useful,
    Filler,
    Trap
    """
    display_name = "filler item Type weight"
    # supports_weighting = True
    min = 1
    valid_keys = {
        "Useful",
        "Filler",
        "Trap",
    }
    # all keys must be present and values must be integers >= 0
    schema = Schema({
        "Useful":int,
        "Filler":int,
        "Trap":int,
    })

    default = {
        "Useful" : 3,
        "Filler" : 5,
        "Trap" : 2,
    }

class UsefulWeigh(OptionCounter):
    """
    Choose the weigh of the Useful items that gets generated in the pool of filler items.
    ValidOnes: Get a Break, Extra Coin,Progress Token
    """
    display_name = "Useful Items Weight"
    # supports_weighting = True
    min = 1
    valid_keys = {
        "Get a Break", "Extra Coin","Progress Token"
    }
    # all keys must be present and values must be integers >= 0
    schema = Schema({
        "Get a Break":int, "Extra Coin":int,"Progress Token":int
    })

    default = {valid_key: 5 for valid_key in valid_keys}

class TrapWeigh(OptionCounter):
    """
    Choose the weigh of the type of filler that gets generated in the pool of filler items.
    ValidOnes: "Rush", "Half Score", "Color Shift", "Chain Breaker", "Combo Killer",
    """
    display_name = "Trap Items Weight"
    # supports_weighting = True
    min = 1
    valid_keys = {
        "Rush", "Half Score", "Color Shift", "Chain Breaker", "Combo Killer",
    }
    # all keys must be present and values must be integers >= 0
    schema = Schema({
        "Rush": int,
        "Half Score": int,
        "Color Shift": int,
        "Chain Breaker": int,
        "Combo Killer": int,
    })

    default = {valid_key: 5 for valid_key in valid_keys}



#endregion

#region deathlink

class DeathLink(Choice):
    """
    Enable Deathlink for the game.

    Can be modified again on the client.
    """
    display_name = "Death Link"
    option_off = 0
    option_on = 1
    default = 0

class DeathlinkSend(Choice):
    """
    Pick How you want to send a Deathlink.

    GameOver: Sends a deathlink when trigger a game-over.
    Life: Sends a deathlink when lose a life including the last one.

    Can be modified again on the client.
    """
    display_name = "Deathlink Send Type"
    option_game_over = 0
    option_life = 1
    default = 0

class DeathLinkReceiving(Choice):
    """
    Pick How you want to receive a Deathlink.

    Pops a life: removes a life if able without trying to kill the player, otherwise it curse it.
    Curse: Tries to kill the player by rushing the game.
    GameOver: Removes all extra lives before Cursing the player.

    Can be modified again on the client.
    """

    display_name = "Deathlink Receive Type"
    option_pops_a_life = 0
    option_curse = 1
    option_game_over = 2

    default = 1

#endregion

# region modifiers

class ClearScoreMultiplier(Range):
    """
    Multiplier percentage for scores needed to beat each level.

    Logic doesn't account for this, can be modified again on the client.
    """
    display_name = "Clear Score Multiplier"
    range_start = 10
    range_end = 300
    default = 100

class LevelSpeedIncrement(Range):
    """
    Modify the Speed on each level.
    The game oscillates between 50 and 90.

    Logic doesn't account for this, can be modified again on the client.
    """
    display_name = "Level Speed Adjustment"
    range_start = -20
    range_end = 20
    default = 0

class AceTimeIncrement(Range):
    """
    Extra seconds added for Ace-Time scores.

    Logic doesn't account for this, can be modified again on the client.
    """
    display_name = "Ace-Time Increment"
    range_start = 0
    range_end = 120
    default = 0

#endregion

# dataclass

@dataclass
class ZumaDeluxeOptions(PerGameCommonOptions):

    ##goal setup
    game_mode: GameMode
    goal: Goal
    goal_mode: GoalMode
    sun_idol: SunIdol
    sun_idol_required: SunIdolRequired
    sun_idol_unlock: SunIdolUnlock

    ##logic
    difficulty: Difficulty
    # point_sanity: PointSanity
    # trick_shots_locations: TrickShotsLocation
    coins: Coins
    gaps: Gaps
    combo: Combo
    max_combo: MaxCombo
    chain: Chain
    ace_time: AceTime

    ##Gauntlet
    gauntlet_levels: GauntletLevels
    gauntlet_amount: GauntletLevelAmount
    gauntlet_difficulty: GauntletDifficulty

    ##Adventure
    adventure_levels: AdventureLevels
    adventure_amount: AdventureLevelAmount

    ##items
    maximum_starting_lives: MaximumStartingLives
    weight_of_items: WeighOfItems
    useful_weight: UsefulWeigh
    trap_weight: TrapWeight

    ##deathlink
    deathlink: DeathLink
    deathlink_send: DeathlinkSend
    deathlink_receive: DeathLinkReceiving

    ##modifiers
    score_modifier: ClearScoreMultiplier
    speed_modifier: LevelSpeedIncrement
    ace_time_modifier: AceTimeIncrement



option_groups = [
    OptionGroup(
        "Goal Options",
        [
            GameMode,
            Goal,
            GoalMode,
            SunIdol,
            SunIdolRequired,
            SunIdolUnlock,
        ]
    ),
    OptionGroup(
        "Logic Options",
        [
            Difficulty,
            Coins,
            Gaps,
            Combo,
            MaxCombo,
            Chain,
            AceTime,
        ]
    ),
    OptionGroup(
        "Gauntlet Options",
        [
            GauntletLevels,
            GauntletLevelAmount,
            GauntletDifficulty,
        ]
    ),
    OptionGroup(
        "Adventure Options",
        [
            AdventureLevels,
            AdventureLevelAmount,

        ]
    ),
    OptionGroup(
        "Item Options",
        [
            MaximumStartingLives,
            WeighOfItems,
            UsefulWeigh,
            TrapWeight,
        ]
    ),
    OptionGroup(
        "Modifier Options",
        [
            ClearScoreMultiplier,
            LevelSpeedIncrement,
            AceTimeIncrement,
        ]
    ),
]
