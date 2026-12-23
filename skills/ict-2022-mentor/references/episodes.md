# Episode guide

One entry per episode, in numeric order. Refs open with `scripts/lookup.py show REF`.
Every notes file has the same eight parts: Part 1 overview (1.x), Part 2 slides, Part 3 connections, Part 4 definitions and worked examples, Part 5 glossary, Part 6 mistakes, Part 7 revision, Part 8 self-assessment. Each entry gives the core lesson, the points taught, a limit to keep in mind and an exercise. The full points are in `lessons/episode-NN.md`, which also works without the library. Each `Evidence` line is a summary; read the episode's own caveats before describing a result. Some recording dates are inferred by the note-taker; see section 1.1 (or 1.2) of the episode.

Section numbers differ slightly: Part 1 has fewer sections in Episodes 39–41, and quiz numbering restarts between conceptual and application questions from Episode 22 (the helper numbers them straight through).

Notes live at `EpisodeN_Lecture_Study_Notes/Lecture_Study_Notes/Complete_Study_Notes.md`, with `screenshot_index.md`, `screenshots/` and `diagrams/` beside them. Exceptions: Episode 1 is under `Introduction_Episode1_Lecture_Study_Notes/`, and Episode 4 repeats its own folder name instead of `Lecture_Study_Notes`. The helper resolves these.

## Episode 1

Expectations: responsibility, demo before live, one good setup a week. Expectations before any technique: who the course is for, why the model is deliberately small, what live money does to behaviour, and one small live ES trade.

- Recorded: Wed 19 Jan 2022 · Market: /ESH22 2-min · Evidence: live trade + talk
- Teaches: Judge by a week, not by perfection; A deliberately small model; Yearner, learner, earner; His levels are study material; Drills decide results; Proof: live account, MT4 and replay; What live money changes; Own the result; Handles, ticks and micros; Precision belongs to direction and target; Clean charts and the liquidity matrix; One good setup a week; Scaling and other markets. Details: [lesson 1](lessons/episode-01.md)
- Limit: He posts levels to study, not setups to take. E1:S16
- Start with: E1:3.1, E1:3.2, E1:S16, E1:S40
- Mistakes: E1:P6 · Revision: E1:P7 · Drill: `quiz 1` · Homework/practice: E1:S18
- Exercise: You cannot afford the margin for one ES contract and have won three demo trades. What would he say about size? (E1:S26, E1:S36)

## Episode 2

Elements of a setup: weekly bias, stop hunt, structure break, 2-minute gap, premium/discount matrix. The elements of one setup: weekly bias, a hunt the wrong way, a run on stops, a break in market structure, a 2-minute fair value gap, and a target on the other side of 50%.

- Recorded: Fri 21 Jan 2022 · Market: NQH2022 · Evidence: live trade, analysis in hindsight
- Teaches: Weekly candle gives the bias; One setup can be the week; The draw: stops or an imbalance; The hunt goes the wrong way first; Stops are the counterparty; A run above highs is not an entry; The 1-, 2- and 3-minute charts; Bearish fair value gap; Late is fine, chasing is not; Sell while candles are rising; Liquidity matrix: premium and discount; Closing an imbalance; Nearest target, then stop; Bigger legs, small size; Beginners draw the levels; Homework: count the handles; Morning window. Details: [lesson 2](lessons/episode-02.md)
- Limit: A run above highs is not an entry; the short-term low must break first. E2:S31
- Start with: E2:3.1, E2:3.3, E2:S27, E2:S33, E2:S40
- Mistakes: E2:P6 · Revision: E2:P7 · Drill: `quiz 2` · Homework/practice: E2:S50, E2:S44, E2:S49
- Exercise: Bearish week, equal highs have been run, but no short-term low has broken. What do you do? (E2:S31)

## Episode 3

Internal range liquidity and market structure shifts; fair value gap entry; session windows. The core intraday model: mark stops on the 15-minute chart, wait for a raid, then a market structure shift on the 3-, 2- or 1-minute chart, enter the fair value gap it leaves, and aim for nearby liquidity.

- Recorded: Tue 25 Jan 2022 · Market: NQ 15/2/1-min · Evidence: live trade + lesson
- Teaches: Mark the pools, then go down; A shift is not a break; The condition that makes it count; Fair value gap; Order block: a change in delivery; Targets in order; Internal range liquidity; Engineered liquidity; Slippage or no fill; Step 3 to 2 to 1; Sessions to mark; Hours, lunch and afternoon; Clean chart when trading; Pressure is not his explanation; Two stacked gaps; Target first means no trade; Managing the open trade; His risk figures; Exit at the near edge; Test it by trying to break it. Details: [lesson 3](lessons/episode-03.md)
- Limit: No candle close beyond the swing is needed here; Episode 6 prefers one. E3:S16, E6:S24
- Start with: E3:3.1, E3:S6, E3:S16, E3:S17, E3:S46, E3:S51, E3:7.1
- Mistakes: E3:P6 · Revision: E3:P7 · Drill: `quiz 3` · Homework/practice: E3:S48
- Exercise: Price breaks a 2-minute swing high but no low was raided before it. Is this a shift? (E3:S9, E3:S12)

## Episode 4

Worked examples of Episode 3, including gaps and shifts that did not qualify. Two hindsight examples that teach when the Episode 3 model qualifies, when it does not, and what to record.

- Trades of Wed 26 and Thu 27 Jan 2022 · Market: ES 2-min, NQ 5-min · Evidence: hindsight examples
- Teaches: Frame the range first; 08:30 starts the hunt; Shift without a gap: no trade; Raid without a shift: no trade; Worked ES short; You need not catch it all; What to measure; Start higher, work down, look back; A gap can be used twice; Several targets in discount; Use your own feed. Details: [lesson 4](lessons/episode-04.md)
- Limit: A stop run with no shift, or a shift with no gap, is not the setup. E4:S7, E4:S28
- Start with: E4:3.1, E4:3.3, E4:S7, E4:S14, E4:S28
- Mistakes: E4:P6 · Revision: E4:P7 · Drill: `quiz 4` · Homework/practice: E4:S17, E4:S22, E4:S35
- Exercise: A high is raided at 09:40, price keeps climbing and no short-term low breaks. What now? (E4:S28)

## Episode 5

Contracts and rollover, daily range template, two setup patterns, afternoon session. A time template for index futures: which contract, which levels, a morning and an afternoon window around a no-trade lunch, and only two entry patterns.

- Recorded: Tue 1 Feb 2022 · Market: ES, NQ · Evidence: paper/demo and hindsight
- Teaches: Which contract month; New York time, four lines; Lunch is for standing aside; Morning: in before 11:00; Levels before 08:30; Three drives into an old high; Displacement or anemic; Patterns fail; Why opposite stops are the target; Direction comes from the daily chart; Afternoon: first swing after 13:30; Only two patterns; The frightening candle is the entry; Daily profiles; Closing acceleration; Leverage and overtrading; Season and news. Details: [lesson 5](lessons/episode-05.md)
- Limit: Patterns fail; direction still comes from the daily chart. E5:S32, E5:S38
- Start with: E5:3.1, E5:S24, E5:S29, E5:S34, E5:S41, E5:S48
- Mistakes: E5:P6 · Revision: E5:P7 · Drill: `quiz 5` · Homework/practice: E5:S41, E5:S46
- Exercise: A clean setup appears at 11:40 New York, and another at 12:20. What does he do? (E5:S19, E5:S21)

## Episode 6

Market Efficiency Paradigm; precise gap and structure-shift rules; internal/external liquidity. The exact rules for the fair value gap and the market structure shift, replayed on NQ and shown as a paper short.

- Recorded: Thu 3 Feb 2022 · Market: NQ · Evidence: paper trade + replay
- Teaches: Read stops, not shapes; Market efficiency paradigm; Time before price; Bearish gap, candle by candle; Entry and stop on the gap; Context for the gap; Displacement and the close; Gap inside the displacement range; Break is an idea, not an entry; Bullish mirror; Anchor left of 08:30; Do not trust the first 09:30 run; A shallow poke is not a setup; Three chances; Inside target, then outside target; Leave the stop until structure breaks; The paper short; Micros instead of a tighter stop; Replay for practice. Details: [lesson 6](lessons/episode-06.md)
- Limit: A broken low is an idea, not an entry, and overlapping candles do not qualify. E6:S23, E6:S66
- Start with: E6:3.1, E6:3.2, E6:3.3, E6:3.4, E6:S24, E6:S66
- Mistakes: E6:P6 · Revision: E6:P7 · Drill: `quiz 6` · Homework/practice: E6:S17
- Exercise: A wick dips under the short-term low after a stop run and closes back above it. What does this lesson say? (E6:S24, E6:S29)

## Episode 7

Daily bias, the consolidation hurdle, divergence between indices, student risk. How to hold a daily bias, what to do when the daily chart stalls at its midpoint, and how the S&P can time a NASDAQ trade.

- Recorded: Tue 8 Feb 2022 · Market: NQ, ES, YM · Evidence: live trade + lesson
- Teaches: What daily bias is; Bias sets size; Consolidation hurdle; No bias is not no trading; After a target is run; Few opposite days in a strong leg; Use the extreme of an inside candle; Pick the more liquid high; Target near midpoint plus stops; Protraction first; Time one index with another; Crack in correlation; Refusal, not buying; Leaders; The live day; Left side and hard right edge; Turtle soup, his meaning; Losses and goals; P&L is not balance. Details: [lesson 7](lessons/episode-07.md)
- Limit: Divergence is not a stand-alone signal, and bias is weak in mid-range. E7:S62, E7:3.2
- Start with: E7:3.1, E7:3.2, E7:3.3, E7:3.4, E7:S28, E7:S64
- Mistakes: E7:P6 · Revision: E7:P7 · Drill: `quiz 7`
- Exercise: Your NQ chart has no gap or shift after a sell-side run but ES has both. What did he do in that position? (E7:S42, E7:S54, E7:S56)

## Episode 8

The model in forex; kill zones; projections; component currencies. The index-futures model carried over to forex with EURJPY: daily context, a New York time window, and a projected target when no old high is near.

- Recorded: Thu 10 Feb 2022 · Market: EURJPY, 6E, 6J · Evidence: hindsight
- Teaches: Same sequence on forex and on the daily chart; Forex windows; New York clock or it fails; Asia and London close; Both swings before an entry; Two gaps in one leg; Target when there is no range; The 10 February projection; Draw is an aim, not a promise; Expansion, pause, expansion; Checking a cross pair; Why he avoids yen pairs; One data feed for forex; Box the setup before zooming; Hindsight walkthrough. Details: [lesson 8](lessons/episode-08.md)
- Limit: Forex hours differ from index hours; the draw is an aim, not a promise. E8:S33, E8:S17
- Start with: E8:3.1, E8:3.3, E8:3.4, E8:3.5, E8:3.6
- Mistakes: E8:P6 · Revision: E8:P7 · Drill: `quiz 8`
- Exercise: At 13:30 New York a forex pair takes a low, then a high, and leaves a gap. Does it fit this lesson's forex setup? (E8:S33, E8:S67)

## Episode 9

Power of 3 and the New York afternoon; overnight-run rule; order blocks. Power of 3 as a way to buy the false move under the open, plus an index rule: after a large overnight run, skip the morning and trade the afternoon.

- Recorded: Tue 15 Feb 2022 · Market: NQ, 14–15 Feb · Evidence: hindsight
- Teaches: Power of 3; The opening price; Judas swing; Five questions under the open; Bullish order block; Overnight-run rule; Do not chase; The low everyone hides behind; Bodies, not wicks; Three questions before a one-minute entry; The 15 February plan; Expect heat; His micro dollar figures are half; Second entry; Swept low is unlikely to be revisited; Daily gap as target, known only after the close; Practical close; Choppy conditions; Other traders as sentiment. Details: [lesson 9](lessons/episode-09.md)
- Limit: The overnight-run rule is for index futures only. E9:3.5
- Start with: E9:3.1, E9:3.4, E9:3.5, E9:3.6, E9:S33, E9:S38
- Mistakes: E9:P6 · Revision: E9:P7 · Drill: `quiz 9`
- Exercise: A wick goes 9 points under your entry, the body closes in the gap and the stop is untouched. What now? (E9:S87, E9:S88, E9:S89)

## Episode 10

Calendar, midnight open, opening range, close-proximity entries, gap search, breaker, leverage. Daily bias asked as one question, above or below the open, combined with the news calendar, a measured opening range and a step-down search for the first gap.

- Recorded: Thu 17 Feb 2022 · Market: NQ · Evidence: paper/demo and hindsight
- Teaches: The one bias question; Read the calendar first; Midnight open for the daily range; Opening range as he defines it; Close-proximity entry; Accumulate, manipulate, distribute on a bearish day; Why he was bearish; Hold the bias to the target; Three-candle swing; Fifteen-minute bellwether; First gap from five down to one; Two gaps stacked; Bearish breaker stop; Lowest-threshold entry; Low-timeframe gap against the bias; Discount margin danger; The 582% account is paper; Margin hikes warn; Other sessions; Practice routine; Losing is the job. Details: [lesson 10](lessons/episode-10.md)
- Limit: The opening-range span limits where to sell; it is not a target. E10:3.2
- Start with: E10:3.1, E10:3.2, E10:3.3, E10:3.4, E10:3.5, E10:3.7
- Mistakes: E10:P6 · Revision: E10:P7 · Drill: `quiz 10` · Homework/practice: E10:S83
- Exercise: A bearish day falls 150 points without a setup inside the opening range. Should you sell now? (E10:S23, E10:S82)

## Episode 11

Midnight versus 8:30, nested highs, behaviour after a big win. A real one-contract short explained from daily target to brokerage statement, and the rule of standing aside after a large win.

- Recorded: Tue 22 Feb 2022 (trade Mon 21 Feb) · Market: NQH2022 · Evidence: live trade
- Teaches: Premium rally as the sell; Two reference opens; Down-close candle trap; Bodies matter inside the gap; Ranks of swing highs; Nesting supports the short; Practise with halos; Entry and confirmation; Second chance entry; Holiday hours and the gap; Open-ended exit; Take profit after the reopen gap; After a big win; Enough is enough; Tuesday follow-up; Trader style; Statement split by settlement; The day's other trades. Details: [lesson 11](lessons/episode-11.md)
- Limit: He held through a holiday halt; the notes flag the gap risk. E11:S35, E11:3.5
- Start with: E11:3.1, E11:3.2, E11:3.3, E11:3.6
- Mistakes: E11:P6 · Revision: E11:P7 · Drill: `quiz 11`
- Exercise: A statement shows −$2,755 and then +$7,675 for one short from 13,858.25 to 13,612.25. Was the first line a loss? (E11:S48)

## Episode 12

Advanced market structure: short-, intermediate- and long-term swings, order blocks, institutional order flow, no-trade reasons. Rank swings by what they did: a swing made while filling an imbalance is an intermediate-term high or low, and the trade idea lives or dies on it.

- Recorded: Thu 24 Feb 2022 (setup 16–18 Feb) · Market: NQ · Evidence: hindsight
- Teaches: Two questions only; Daily is the parent; Rebalance rule; Weak intermediate-term high; Key level cancels the idea; Order block is a series; Aggressive or confirmed entry; Which break counts; Projection from the failing high; Institutional order flow; Timeframe roles; False bull flag; One-sided test; Neutral is a position; Algorithm as a premise; Why fast candles get refilled; Homework. Details: [lesson 12](lessons/episode-12.md)
- Limit: The aggressive entry skips the structure break and is an advanced variant. E12:S50
- Start with: E12:3.2, E12:3.4, E12:3.6, E12:3.8, E12:S20, E12:S34, E12:S59
- Mistakes: E12:P6 · Revision: E12:P7 · Drill: `quiz 12` · Homework/practice: E12:S6, E12:S73
- Exercise: You are short. Price trades above the high that filled the gap. Do you add, reverse, or step aside? (E12:S56, E12:S70)

## Episode 13

Theory in action: bullish order block, Judas swing, stops, pyramiding. Episode 12's structure in simpler terms on a paper-traded long: a down-close candle, the gap it leaves and a target of buy stops, then scaling in smaller each time.

- Recorded: Fri 25 Feb 2022 · Market: MNQ · Evidence: demo
- Teaches: High-probability bullish order block; Counter-move after the target is hit; Related index helps; Equal highs are a target; Drop after the equities open; Block inside a block; Adding on held retracements; Pyramid three, two, one; Stop handling; The paper result; Going live; Plan before entry; Protect the month; Why a demo; Goals; Losses are certain. Details: [lesson 13](lessons/episode-13.md)
- Limit: Demo trade; pyramids start largest and shrink. E13:S38, E13:3.6
- Start with: E13:3.2, E13:3.4, E13:3.5, E13:3.6, E13:3.7
- Mistakes: E13:P6 · Revision: E13:P7 · Drill: `quiz 13`
- Exercise: Price has left the block. Where does the stop belong, and why not inside the candle? (E13:S35, E13:S36)

## Episode 14

A demo long from the limit order to the exit, watched at high speed. One paper trade recorded from order ticket to exit: structure shift, limit order at the gap, checkpoints on the way up and a changed exit plan.

- Recorded: Mon 28 Feb 2022 · Market: MNQ 1-min · Evidence: demo
- Teaches: Setup and limit entry; Bracket before the fill; Watch candles, not money; Gaps above are checkpoints; Old high traps sellers; Partial plan; He changed the plan; Related index check; Result. Details: [lesson 14](lessons/episode-14.md)
- Limit: The stop was changed before the fill and never widened after it. E14:3.5
- Start with: E14:3.1, E14:3.4, E14:3.5, E14:3.6
- Mistakes: E14:P6 · Revision: E14:P7 · Drill: `quiz 14`
- Exercise: You planned partials, but price nears the main objective. May you close everything? (E14:S24)

## Episode 15

A narrated live long; stop run after the open; no hard stop as an exception. A live one-contract long at the 09:30 open: let the stop run happen first, buy in discount, take profit at a gap in premium.

- Recorded: Wed 16 Mar 2022 (FOMC day) · Market: /NQM22 1-min · Evidence: live trade
- Teaches: Opening-bell sequence; Do not buy the first touch at the bell; Narrative explains the stop run; Gap needs the third candle closed; No hard stop, as an exception; Target in premium; What a good trade looks like after entry; FOMC day; Benchmark, not promise; Exit and stopping. Details: [lesson 15](lessons/episode-15.md)
- Limit: Trading without a hard stop is an exception he does not encourage. E15:3.4
- Start with: E15:3.1, E15:3.2, E15:3.4, E15:3.6
- Mistakes: E15:P6 · Revision: E15:P7 · Drill: `quiz 15`
- Exercise: It is an FOMC day and your stop at entry is hit at 09:45. What would he do? (E15:S21)

## Episode 16

Several setups in one day; body-anchored projections; lunch and afternoon; back-testing. One daily bias can give several separate entries: 1 April 2022 on the S&P future taken apart from daily chart to one-minute, morning shorts then an afternoon turn.

- Recorded: Fri 1 Apr 2022 · Market: ESM2022 · Evidence: hindsight
- Teaches: Several setups, few trades; Swing high after a stop run; Daily block as the objective; Both opens, false move first; Body-anchored projection; Pick a projection by story; Bearish checklist; Higher chart decides, lower executes; Partials in a sequence; Leave the stop alone; Missed trades; Friday afternoon turn; Mitigation block long; Old high as support; Two stacked gaps; Futures and forex; No order book; Back-test and journal; Unique model. Details: [lesson 16](lessons/episode-16.md)
- Limit: Projections refine a target the story already supports. E16:S21
- Start with: E16:3.1, E16:3.2, E16:3.3, E16:3.4, E16:S50
- Mistakes: E16:P6 · Revision: E16:P7 · Drill: `quiz 16` · Homework/practice: E16:S52, E16:S54
- Exercise: It is 12:20 and a new short setup prints. You also have a working target order. What is allowed? (E16:S35)

## Episode 17

Adapting the model to New York forex: round numbers, news, opening price, exits. The same model moved to EUR/USD on 5 April 2022: what stays the same and what changes for forex (hours, opening price, round numbers, spread).

- Recorded: Tue 5 Apr 2022 · Market: EUR/USD · Evidence: hindsight, not a taken trade
- Teaches: Daily setup on a pair; Round-number levels; Projection that agrees with liquidity; Forex kill zone; After ten o'clock; Which opening price; Rally first on a bearish day; Intermediate-term high should hold; News is a time, not data; Entry is the gap; Cover before the exact level; Trade figures; Draw levels while learning; Pair-specific news. Details: [lesson 17](lessons/episode-17.md)
- Limit: He did not take this trade; forex exits allow for spread. E17:S48, E17:3.4
- Start with: E17:3.1, E17:3.2, E17:3.4, E17:S39, E17:S47, E17:S48
- Mistakes: E17:P6 · Revision: E17:P7 · Drill: `quiz 17`
- Exercise: It is 10:20, there was no ten o'clock news and a EUR/USD setup appears. What does he advise? (E17:S47)

## Episode 18

Chart layout, previous day levels, parent and child gaps, order block theory, stacked gaps. A step-by-step forex day (EUR/USD, 7 April 2022) from daily bias to a five-minute entry, with his fullest definition so far of a bearish order block.

- Recorded: Thu 7 Apr 2022 · Market: EUR/USD · Evidence: hindsight
- Teaches: Linked top-down layout; No new trades from a phone; Commit to one bias; A touch of the gap is enough; Frame the day with yesterday; New York clock and midnight line; Run, displacement, gap; Parent and child gaps; Easy-fill entry and size; What a bearish order block is; Change in the state of delivery; Stop beyond the intermediate high; London low was not his trade; Order handling; Result; Losses and win rate; Skip the extra tools; Weekly review; Gold is event-driven. Details: [lesson 18](lessons/episode-18.md)
- Limit: Hindsight example with no stop price or ratio given. E18:P6
- Start with: E18:3.1, E18:3.5, E18:S43, E18:S50, E18:S52
- Mistakes: E18:P6 · Revision: E18:P7 · Drill: `quiz 18` · Homework/practice: E18:S62
- Exercise: Price does not return to the last up candle. Is the order block invalid? (E18:S51)

## Episode 19

Reading and passing on forex charts, then the ES session of Tue 19 Apr. How a daily retrace to the middle of its range became a next-day long on the S&P future, how to choose between the midnight and 08:30 opens, and when a chart offers nothing.

- Recorded: Wed 20 Apr 2022 · Market: DXY, EUR/USD, GBP/USD, ES · Evidence: hindsight
- Teaches: Daily range to next-day bias; Order-block targets in order; Purge and revert; Choosing the opening price; Not the platform's daily open; Judas swing and its small version; Equal highs trap; Pair the orders before entering; Entry on 19 April; Order block as a bookmark; Bodies tell the story; Do not call tops; Contrarian trades are not for new students; No bias after the objective is met; Nothing here; Modest goal; Coin-flip test; Trading as a recipe; Four session questions; Old highs and lows first; Demo habits; Thin after holidays. Details: [lesson 19](lessons/episode-19.md)
- Limit: Contrarian trades are not for newer students. E19:S20
- Start with: E19:3.2, E19:3.3, E19:3.5, E19:S42, E19:S52, E19:S63
- Mistakes: E19:P6 · Revision: E19:P7 · Drill: `quiz 19` · Homework/practice: E19:S75
- Exercise: Should a new student copy the euro bounce trade shown here? (E19:S38)

## Episode 20

A London-session short with the dollar as barometer; displacement test. Placed outside the YouTube model, E20:S5. A London-session forex example: the dollar index reaching a level named the night before marks a euro run above last week's high as false, followed by a two-minute gap short.

- Recorded: Thu 21 Apr 2022 · Market: DXY, EUR/USD · Evidence: hindsight
- Teaches: Status of this lesson; London window; How the dollar level was chosen; Barometer test for a false breakout; Clean highs are targets; Displacement test; Two-minute short; Percentage risk; Targets; Not every move. Details: [lesson 20](lessons/episode-20.md)
- Limit: Outside the core model, by his own description. E20:S5
- Start with: E20:3.2, E20:3.3, E20:S16, E20:S21
- Mistakes: E20:P6 · Revision: E20:P7 · Drill: `quiz 20`
- Exercise: A gap forms but the next candle just sits at its edge. Use it? (E20:S16)

## Episode 21

Risk on/off, two opening prices, the too-heavy day, two gaps, no overnight holds. What the midnight and 08:30 opens are for, how a rising dollar supports a bearish index view, and what to do when a market is too heavy to give the usual rally.

- Recorded: Tue 26 Apr 2022 · Market: DXY, ESM2022 · Evidence: hindsight
- Teaches: Dollar and risk appetite; Order block levels; Draw sets the daily expectation; Two opens, two sessions; Too heavy to rally; The full model was absent; Two gaps in London; Power of three can be tiny; New York clock; Seven o'clock review; The 09:30 open; Close what you cannot watch; Intraday only; Oversold is not a reason to buy; Wrong and missed trades; Stop timing; Reading a four-minute chart. Details: [lesson 21](lessons/episode-21.md)
- Limit: On a too-heavy day the usual rally may never come. E21:S25
- Start with: E21:3.2, E21:3.3, E21:3.4, E21:S28, E21:S32
- Mistakes: E21:P6 · Revision: E21:P7 · Drill: `quiz 21`
- Exercise: A bearish day gives no rally above 08:30's open. What are your options? (E21:S25, E21:S50)

## Episode 22

Draw on liquidity over order blocks; stops; swing hierarchy; SMT divergence; fib settings. 29 April 2022: the long-named daily lows are hit, his Nasdaq short is rebuilt from the tape (3, 2, then 1 contract), and the two indices disagree at the high.

- Recorded: Fri 29 Apr 2022 · Market: ES, NQ June · Evidence: after-close review of that day
- Teaches: Destination before entry pattern; Bodies respect, wicks reach; Four-question sell checklist; Premium by old high; Structure versus narrative; Nearest reasonable stop pool; Minimum stop; Afternoon window; One gap or two; Fractal inside the move; Rank of highs; Refine the block; Small patterns are subordinate; Largest size first; Exit just in front of the level; Divergence between indices; Fibonacci anchors; Projections as profit areas; Close-proximity entry and sell model; Life limits trading. Details: [lesson 22](lessons/episode-22.md)
- Limit: The refined block entry is tape reading, not the core model. E22:S45
- Start with: E22:3.1, E22:3.2, E22:3.3, E22:3.5, E22:3.6, E22:S23
- Mistakes: E22:P6 · Revision: E22:P7 · Drill: `quiz 22`
- Exercise: Two bearish gaps sit one above the other and your stop is between them. Problem? (E22:S30, E22:S31)

## Episode 23

FOMC legs, sweep versus run, wick versus body projections. FOMC day, 4 May 2022: the target of the first bearish move, a discount gap marked in advance, is also the entry for the larger rally through Tuesday's high.

- Recorded: Wed 4 May 2022 (FOMC) · Market: MNQM2022 1-min · Evidence: planned live + hindsight
- Teaches: One level, two uses; News pattern; Sweep or run; Marked before the fact; Short stop; Do not upset the gap; Bodies held the level; Projecting the target; Wicks for violent events; Half of the range; Eight trades, pick one; Before the release is gambling; Buy at the turn. Details: [lesson 23](lessons/episode-23.md)
- Limit: He says not to trade before the release; the video has cuts. E23:S31, E23:S14
- Start with: E23:3.1, E23:3.2, E23:3.3, E23:3.6, E23:S31
- Mistakes: E23:P6 · Revision: E23:P7 · Drill: `quiz 23`
- Exercise: Price spikes above yesterday's high at 14:01 on FOMC day. Is the rally confirmed? (E23:S5, E23:S12)

## Episode 24

Responsibility, a no-setup day, the two entry models, handling losses. Responsibility before patterns; why the model gave no trade on 5 May 2022; and two diagrams of where its setups form.

- Recorded: Thu 5 May 2022 · Market: community posts, NQ/ES · Evidence: lesson and review
- Teaches: Location is not an entry; No displacement, no trade; Absence of a trade is useful; Diagram A; Above and back below is not enough; Diagram B; Two ways only; Opinion versus instruction; Practice order; Own the result; Lucky impulse; Expect losses; A missed move is a loss; Mindset outweighs patterns; Why highs before payrolls; Homework. Details: [lesson 24](lessons/episode-24.md)
- Limit: Reaching the location is not an entry, and study posts are not advice. E24:S28, E24:S12
- Start with: E24:3.2, E24:3.3, E24:3.4, E24:3.6, E24:S28, E24:S41
- Mistakes: E24:P6 · Revision: E24:P7 · Drill: `quiz 24` · Homework/practice: E24:S42
- Exercise: Price rallies only halfway into an old bearish gap and turns. Can the model still apply? (E24:S39, E24:S40)

## Episode 25

Daily rebalance theory; the premium rule for the entry gap; the 5 → 4 → 3 → 2-minute drill-down. After a very large down day, the next day's rally back to the prior day's low can be a false recovery. The 10 May 2022 S&P short shows the whole model around it.

- Recorded: Tue 10 May 2022, evening · Market: ESM2022 · Evidence: hindsight review; demo only
- Teaches: Daily rebalance; Rally that tricks buyers; Order of the liquidity runs; Premium-only rule; Drop down until the gap shows; Initial stop; When to tighten; Partials; Indecisive daily candle; Clock; Sessions; Lunch delivery; Order block high; May tendency; Do not pick bottoms; Smart money exit; Algorithm claim; Learning plan; Works beyond indices. Details: [lesson 25](lessons/episode-25.md)
- Limit: Daily rebalance is shown on one example; never sell a gap in discount. E25:3.2, E25:S35
- Start with: E25:3.2, E25:3.4, E25:S25, E25:S35, E25:S38, E25:S43
- Mistakes: E25:P6 · Revision: E25:P7 · Drill: `quiz 25` · Homework/practice: E25:S21, E25:S51
- Exercise: In a short, the only gap lies below half of the displacement leg. Take it? (E25:S35, E25:S37)

## Episode 26

Tape reading a counter-trend long after the sell-side is taken; bullish order blocks; not rushing the stop. A live paper-traded long against a bearish daily bias on 11 May 2022: sell stops already taken, price in a gap, realistic target at the nearest buy stops.

- Recorded: Wed 11 May 2022, live · Market: ESM2022 1-min · Evidence: paper trade, narrated live
- Teaches: When going against the daily bias is reasonable; Realistic and extreme target; Bullish block level; Order flow test; Structure-based stop; Unhurried stop; Who supplies the target; Actual executions; Tape reading needs no position; Ignore profit figures; Dim used levels. Details: [lesson 26](lessons/episode-26.md)
- Limit: Counter-trend, so the target is modest. E26:S6
- Start with: E26:3.2, E26:3.3, E26:3.4, E26:3.5, E26:S9, E26:S17
- Mistakes: E26:P6 · Revision: E26:P7 · Drill: `quiz 26` · Homework/practice: E26:S4, E26:S15
- Exercise: Your counter-trend long reaches the first buy-side pool; the day's high is further. What does he do? (E26:S21, E26:S22)

## Episode 27

Counter-trend afternoon long on a Friday; an execution mistake; annotated back-testing. A counter-trend afternoon long on Friday 13 May 2022, honest exit mistakes, and a method for backtesting with first-person notes.

- Recorded: Fri 13 May 2022, evening · Market: NQ June · Evidence: review of that day's paper trade
- Teaches: Draw need not be hit; Friday squeeze; Buy at or below half; Afternoon clock; Refining entry; Scaling into a gap; Exit errors; Higher-probability choice; Bias comes from backtesting; First-person notes; Own pace; Paper results. Details: [lesson 27](lessons/episode-27.md)
- Limit: Counter-trend, and the exit was sent as the wrong order type. E27:3.5
- Start with: E27:3.2, E27:3.4, E27:3.5, E27:3.6, E27:S12, E27:S22
- Mistakes: E27:P6 · Revision: E27:P7 · Drill: `quiz 27` · Homework/practice: E27:S27, E27:S28
- Exercise: Your target is a weekly high that price has not reached by Friday. Was the setup a failure? (E27:S5)

## Episode 28

Silent recording of an ES long: only the typed chart notes are the instructor's words. A silent, sped-up paper trade on 16 May 2022: long the stronger index, aiming for buy stops at the New York lunch hour. Only orders and typed notes are evidence; reasons are for the later review.

- Recorded: Mon 16 May 2022, live · Market: ESM2022 1-min · Evidence: paper trade; no narration, explanations are the note-taker's
- Teaches: Silent evidence limit; Strength comparison; Lunch-hour target; Patience before the stops are taken; Position and stops; Target covers everything; Outcome; Questions for the review. Details: [lesson 28](lessons/episode-28.md)
- Limit: No narration: do not present the note-taker's reasons as his. E28:3.2
- Start with: E28:3.2, E28:3.3, E28:3.4, E28:S10, E28:S12
- Mistakes: E28:P6 · Revision: E28:P7 · Drill: `quiz 28` · Homework/practice: E28:3.4 (questions to take to Episode 29)
- Exercise: Can Episode 28 alone prove why he chose the entry box? (E28:S4)

## Episode 29

Narrated review of Episode 28: SMT, the stronger index, the quiet day before the Fed chair. The narrated review of the silent 16 May 2022 trade: bullish bias, a quiet day before the Fed, and buying the index that refused a lower low.

- Recorded: Mon 16 May 2022, evening · Market: ES and NQ June · Evidence: review of the paper trade
- Teaches: Bias before the pattern; Narrow day before big news; Divergence picks the market; Short that did not qualify; Long pattern; Close-proximity entry; Adding on the second shift; Exit; One market only; Do not trade the event day; Paper proof has limits. Details: [lesson 29](lessons/episode-29.md)
- Limit: The gap short failed the 50% test; divergence only chose the index. E29:S11, E29:S9
- Start with: E29:3.2, E29:3.3, E29:3.4, E29:3.5, E29:S9, E29:S16
- Mistakes: E29:P6 · Revision: E29:P7 · Drill: `quiz 29`
- Exercise: A bearish gap forms below half of the displacement leg on a day you are bullish. Short it? (E29:S11)

## Episode 30

Afternoon session on a Fed-chair day, built bottom-up from the 1-minute to the daily chart. A bullish afternoon on a Fed chair day (Nasdaq, 17 May 2022): lunch lows are run after a news spike, then price goes to the day's target.

- Recorded: Tue 17 May 2022 · Market: NQ June · Evidence: review of a paper long
- Teaches: Afternoon rule; News spike as a false move; Drop into the imbalance; Who was trapped; Three o'clock delivery; Late entry admitted; Support on the way up; No setup is information; Same story on higher charts. Details: [lesson 30](lessons/episode-30.md)
- Limit: The 14:00 spike and sell-off gave no model short; he calls his fill poor. E30:S14, E30:S11
- Start with: E30:3.2, E30:3.3, E30:S4, E30:S7, E30:S16, E30:S19
- Mistakes: E30:P6 · Revision: E30:P7 · Drill: `quiz 30`
- Exercise: You are bullish, lunch was flat, and price has not yet run the lunch lows. Buy now? (E30:S19)

## Episode 31

Morning short with an old low as target; scout and sniper; stops ahead of lunch. An old low is a target, not support: a morning S&P short on 18 May 2022 aimed at the 16 May low, entered after the open.

- Recorded: Wed 18 May 2022 · Market: ES June · Evidence: executions shown; paper or live not stated
- Teaches: Old low as target; Scout and sniper; Missed the open; Three-chart entry; Stop and trailing; Scaling out; Lunch stop run; Index or forex; Impersonators. Details: [lesson 31](lessons/episode-31.md)
- Limit: He names the direction; entry, stop and exit are the student's job. E31:S6
- Start with: E31:3.1, E31:3.2, E31:3.3, E31:S7, E31:S13, E31:S16
- Mistakes: E31:P6 · Revision: E31:P7 · Drill: `quiz 31`
- Exercise: Price is above an old low that ICT highlights on a bearish day. Buy there as support? (E31:S7)

## Episode 32

Consolidation day: mid-range chop, one move doing three jobs, the market-on-close run. How a consolidation day behaves: after a down-close outside day stops short of an old low, expect chop, then a run of one side after 15:00 and a return to mid-range.

- Recorded: Thu 19 May 2022, evening · Market: ES June · Evidence: review; Episode 33 calls the position a paper trade, E33:S4
- Teaches: Outside day then a near miss; Consolidation-day profile; Wait for the last hour; Middle is a coin toss; Three jobs of the run; The short; Management; Two midpoints; A gap that disappointed; Reading over indicators. Details: [lesson 32](lessons/episode-32.md)
- Limit: Mid-range is a coin toss, and he uses two different midpoints. E32:S10, E32:3.3
- Start with: E32:3.2, E32:3.3, E32:S7, E32:S18, E32:S25, E32:S34
- Mistakes: E32:P6 · Revision: E32:P7 · Drill: `quiz 32`
- Exercise: At 15:03 price breaks above equal highs after a day of chop. Buy the breakout? (E32:S16, E32:S25)

## Episode 33

Fair value gap versus break-and-retest; gaps at each old low; when premium is not required. Wait for the meaningful low to break, then trade the gap it leaves. An old low marks stops; it is not resistance by itself.

- Recorded: Fri 20 May 2022 · Market: ES June · Evidence: review
- Teaches: Which low must break; No gap, no trust; Pattern repeated; Shallow retrace; Premium on the smaller range; Afternoon return; Smaller chart shows the gap; Say there is no setup; Several reasons together; Build your own examples; Family account is not typical; Runner stopped. Details: [lesson 33](lessons/episode-33.md)
- Limit: Without a gap he does not trust an old low as resistance. E33:S18
- Start with: E33:3.2, E33:3.3, E33:S17, E33:S18, E33:S23, E33:S25
- Mistakes: E33:P6 · Revision: E33:P7 · Drill: `quiz 33`
- Exercise: The weekly target is close and price retraces only slightly. Must you wait for premium on the big leg? (E33:S25, E33:S27)

## Episode 34

Sunday opening gap as a level for the week; clean versus sloppy delivery; measuring the right leg. Extend the Sunday opening gap through the week as a level that can hold or cap price, and measure a Fibonacci on the leg that runs in your trade's direction.

- Recorded: Tue 24 May 2022 · Market: ES June · Evidence: review
- Teaches: Sunday opening gap; Most useful in chop; Highs before the dip; Tick-exact gap; Right leg for a long; Common Fibonacci error; Target reached; Sloppy or clean; Lunch retrace; Open gap above; No signals; SMT only mentioned. Details: [lesson 34](lessons/episode-34.md)
- Limit: A trending week can leave the Sunday gap behind; SMT is named, not shown. E34:S20, E34:S3
- Start with: E34:3.2, E34:3.3, E34:S5, E34:S16, E34:S18, E34:S26
- Mistakes: E34:P6 · Revision: E34:P7 · Drill: `quiz 34`
- Exercise: Price is below the Sunday gap and rallies into it in a choppy week. What does he look for? (E34:S11, E34:S18)

## Episode 35

Daily order block levels and mean threshold; plotting SMT; discount after discount. A daily bearish order block has three levels to watch; an early run before 07:00 on 26 May 2022 is followed by a deep retracement and a 09:30 divergence before expansion.

- Recorded: Thu 26 May 2022 · Market: ES and NQ June · Evidence: review; a long is described, no fills shown
- Teaches: Three levels of an order block; Reaching the midpoint; Early run rule; Set up the comparison; Read the divergence; SMT needs a bias; Latest leg as range; Judas swing at midnight; Do not short strength; Price near the block; Outside the usual model; Holiday trading; Impostors; Next target. Details: [lesson 35](lessons/episode-35.md)
- Limit: SMT needs a bias; other tools are used on purpose here. E35:S14, E35:S10
- Start with: E35:3.2, E35:3.3, E35:S3, E35:S7, E35:S14, E35:S23
- Mistakes: E35:P6 · Revision: E35:P7 · Drill: `quiz 35`
- Exercise: Price has already run strongly by 07:00 and you are bullish. What should you wait for? (E35:S23)

## Episode 36

Hourly discount long; which structure shift matters; a raid with no entry; NFP-week rule. Discount and a gap show an oversold market without an indicator; after sell stops were raided on 31 May 2022 he bought the gap and aimed at the morning high.

- Recorded: Tue 31 May 2022 · Market: ES · Evidence: executions shown; paper or live not stated
- Teaches: Oversold without an indicator; No model entry is a clue; Buying the raid; Which shift counts; Trade record; Target named before; Lows left at 08:30; Stop for the week; Contract month; Not a signal feed. Details: [lesson 36](lessons/episode-36.md)
- Limit: The first drop gave no model entry; use the shift that fits the range. E36:S11, E36:S10
- Start with: E36:3.2, E36:3.3, E36:S3, E36:S10, E36:S11, E36:S17
- Mistakes: E36:P6 · Revision: E36:P7 · Drill: `quiz 36`
- Exercise: It is Wednesday of payroll week, you have a good trade and no clear daily target. Continue? (E36:S17, E36:S18)

## Episode 37

The evening before NFP: stop by Wednesday, daily gap that is also a breaker, journaling. Before payrolls: study the release, do not trade it. The 2 June 2022 session shows the Power of Three at a daily gap and how to journal it.

- Recorded: Thu 2 June 2022, evening · Market: ES · Evidence: review; annotations are study notes, not fills
- Teaches: Gap that is also a breaker; Payroll day; Conditional 08:30 view; Finish by Wednesday; Power of Three; Small charts are not noise; Change of view; Spotter not signal; How to journal; Tone of the journal; Lunch stop run. Details: [lesson 37](lessons/episode-37.md)
- Limit: Arrows on the journal chart mark examples, not trades. E37:S21
- Start with: E37:3.2, E37:3.3, E37:S1, E37:S4, E37:S11, E37:S21
- Mistakes: E37:P6 · Revision: E37:P7 · Drill: `quiz 37` · Homework/practice: E37:3.3, E37:S25
- Exercise: You find arrows on his two-minute journal chart. Can you count them as his trades? (E37:S21)

## Episode 38

A failed morning call, changing the bias, a lunch-hour long, and four ways to enter. How to change a bias on 7 June 2022: the 4,070 target failed without a trade or a loss, price showed strength, and a lunch retracement into discount gave a long under a short-term low.

- Recorded: Tue 7 June 2022 · Market: ES and NQ June · Evidence: executions shown; paper or live not stated
- Teaches: Dropping a bias; Signs of the change; Narrative defined; Liquidity voids; Carry the 15-minute gap down; Lunch retrace or consolidation; Which low starts the range; Buying the sell stops; Exits; When to kill the trade; Middle of the move; SMT set-up; Highs for bearish SMT; Four entries; Contract roll; Scalp or day trade; Power of Three clue; Patience twice; High not reached. Details: [lesson 38](lessons/episode-38.md)
- Limit: Dropping a bias may mean stepping aside, not reversing. Liquidity voids are set aside. E38:S4, E38:S7
- Start with: E38:3.2, E38:3.3, E38:S4, E38:S7, E38:S20, E38:S38
- Mistakes: E38:P6 · Revision: E38:P7 · Drill: `quiz 38` · Homework/practice: E38:S26 (checklist)
- Exercise: It is a bullish day and price is retracing, not going sideways, into a discount gap at noon. Must you wait until 13:00? (E38:S21)

## Episode 39

Lunch stop raid, bearish breaker, and the simplified model he gave his son. A large-range sell day on 9 June 2022, and the narrow model he teaches his son: fixed times, a gap toward a known pool, five points, then stop.

- Recorded: Thu 9 June 2022 · Market: ES · Evidence: demo short, no prices shown; his son's results are spoken claims
- Teaches: Lows as a draw, not a turn; Start high, copy down; Bearish Power of Three; Before an afternoon trade; Bearish lunch raid; Bearish breaker; No retest on a sell day; Time and price; Model at 08:30 or 09:30; News days first; Five points then stop; One live trade; Afternoon setup; Called rise first; Trouble in a short; Loss on the day before; Unverified account figures; Match the model to you; Algorithm claims; Take a break. Details: [lesson 39](lessons/episode-39.md)
- Limit: Account figures for his son are unverified; no fills are shown. E39:S23, E39:S12
- Start with: E39:3.2, E39:3.3, E39:S7, E39:S16, E39:S33, E39:S42
- Mistakes: E39:P6 · Revision: E39:P7 · Drill: `quiz 39` · Homework/practice: E39:S44
- Exercise: You made five points live at 08:30 and another gap forms at 09:30. What does the rule say? (E39:S42)

## Episode 40

Keys to daily bias; the model on USD/CAD; an early ES setup; risk-on and risk-off. Six keys to daily bias, shown on 21 June 2022: a news-day USD/CAD short as a model example, and an S&P long he took because a lower dollar meant risk-on.

- Recorded: Tue 21 June 2022 · Market: USD/CAD and ES September · Evidence: USD/CAD is an example, not stated as taken; ES fill shown, account label not explained
- Teaches: Six keys to daily bias; Direction only; Sweet-spot days; Three-candle swing high; Order block as a brake; Wait for the release; USD/CAD example; Stop size and scale; First discount partial; London close; Kill zones by market; Ignore the Fed whipsaw; S&P framework; London sets an extreme; Early setup allowed; S&P fill; Risk-on link; Pick the pair. Details: [lesson 40](lessons/episode-40.md)
- Limit: The USD/CAD short is a model example, not stated as taken. E40:S16
- Start with: E40:3.2, E40:3.3, E40:S7, E40:S14, E40:S18, E40:S37
- Mistakes: E40:P6 · Revision: E40:P7 · Drill: `quiz 40`
- Exercise: A red-folder release is a minute away and price already shows a gap. What is his conservative choice? (E40:S10)

## Episode 41

Final lesson: a failed morning call, the afternoon long, sizing, drawdown control, stop management. The final lesson: a morning call for 3,805.50 fails on 23 June 2022, the afternoon gives the textbook long, and he sets out sizing, drawdown and stop rules.

- Recorded: Thu 23 June 2022, evening · Market: ES September · Evidence: demo example; the live account panel shown is not tied to a trade, E41:S20
- Teaches: Failed morning call; No displacement no short; Nothing new into lunch; After a news call fails; Larger gap below; Afternoon pattern; OTE numbers differ; Teaching example; Afternoon hit the target; Position size; Costs; Compounding; Drawdown ladder; Do not double up; Losses as cost and loan; Too small to trade; Hard stop; Moving the stop; Read delivery instead; Second order and partials; Funded accounts; Demo and time. Details: [lesson 41](lessons/episode-41.md)
- Limit: The worked trade is a teaching example, not his fill; OTE is 62–70% here, 62–79% in Episode 38. E41:S20, E41:S19, E38:S38
- Start with: E41:3.1, E41:3.2, E41:S6, E41:S19, E41:S23, E41:S32, E41:S41
- Mistakes: E41:P6 · Revision: E41:P7 · Drill: `quiz 41` · Homework/practice: E41:S43, E41:S44
- Exercise: Equity $25,000, risk 1%, stop 10 points. How many contracts? (E41:S25, E41:8.2)
