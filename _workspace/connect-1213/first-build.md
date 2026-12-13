# First build: proposal (studio use, Term 1 2027 enquiries; with fitting times part 2)

For her own studio first. No login. Under 10 minutes. Results go to the enquiry's card. Nothing public, no Piano Butler
page linked from her studio site until she says so. Data: one source, `connection-map.json`.

## The path, in order
1. **She pastes an enquiry** into the dashboard (fitting times part 2). The dashboard makes the enquiry card and asks one
   thing: "Restarting or learned before" or "Complete beginner". It makes a one-time check link.
2. **She sends her reply** from a template (her mail app opens; she sends). The reply carries the check link:
   "Before the first lesson, a 10-minute check helps me plan: <link>". Beginners: "a 5-minute warm-up with your child".
3. **The person takes the check** on a phone or computer (screens below). The result goes to the card.
4. **On the card:** five bars, strengths, two or three to raise with their links; for a beginner, the "already knows"
   lines. She sees it before the first lesson.
5. **End of Term 1:** the same check again (one tap on the card makes the link); the card shows then / now.

## Screens: balance check (restarters, "learned but not sure")
1. **Hello.** "This takes about 10 minutes. There are no marks: it shows what is strong and what to raise. Sound on
   please." First name of the student (a first name only), "Last piano exam passed" (None / Preliminary / Grade 1 … 8 /
   Not sure). Start.
2. **Questions**, one at a time, area by area: reading notes, rhythm, keys and scales, listening (sound), each a
   pair of questions per level, climbing while both are right. "I don't know" on every question (no guessing).
   A thin bar shows the five areas.
3. **Playing (self-check).** Four yes / no lines ("I can play a C major scale with each hand, one octave …") and "the
   last piece I played well". Later, optional: a 30-second recording (gap G2/(b); not in the first build).
4. **Result page** (see wording below). "Your teacher sees this too. See you at the first lesson."

## Screens: first lesson preview (complete beginners, with a parent)
1. **Hello, for the parent.** "Five minutes, sound on, sit together. Nothing here can be wrong." The child's first name.
2. **Five little steps** with big pictures: high or low · the black-key groups · a steady beat · long and short ·
   finger numbers. One or two taps each. A line for the parent on each ("Ask: which one is higher?").
3. **A peek at lesson 1:** one picture page (from the Level book, Room 1: how to sit and the hand shape) and "In our
   first lesson we will …" (the lesson 1 lines of the steps).
4. **Result page** for the parent.

## What the result page says (plain words; examples with made-up results)
**Balance check:**
> **Thank you, [first name].** Here is a rough picture, to help plan the first lessons.
> **Strong:** Reading notes (about Level 2) · Keys and scales (about Level 1).
> **To raise first:**
> 1. **Rhythm** (about Level ½). Counting out loud with a steady beat will steady your playing too.
>    Start here: *Read a time signature like a train ticket* · 5 minutes of *How many beats in a bar?*
> 2. **Listening** (about Level 0). A few minutes of ear games a week makes reading and playing easier.
>    Start here: *Ear training, Beginner* (sound on).
> **Playing** (from what you told us): ready for hands-together scales; bring the last piece you played.
> This is a rough picture from a few questions, not an exam. We will check again at the end of the term.

**First lesson preview:**
> **Lovely work, [first name].** [First name] already hears high and low and sees the groups of black keys.
> In our first lesson we will clap a steady beat, hear long and short sounds and learn finger numbers 1 to 5.
> Before then: sit at the piano together for two minutes and find all the groups of two black keys.

## What her card shows (the dashboard)
- Kind, date, five bars with "≈ Grade" for her (bands from the map), right / asked per area, "I don't know" count,
  the self-check lines as written, the two or three to raise with their links (to send on), and later then / now.

## Order of work (each a run; she applies, as now)
1. Dollhouse: `drills.html?check=…` site view reading `connection-map.json` (G1), with a local result only, for her look.
2. Studio + her SQL: `check_results` and the token function, PGlite-tested (G2); the enquiry card and the check link with
   fitting times part 2 (G3, G5).
3. Studio: the card (G4); then the end-of-term re-check (G6).
Later: the 30-second recording (after her yes), the public "Where am I?" for other teachers.

## Questions for the Director (each with a recommendation)
1. Level names on the result page: "about Level 1" (her 1 Nov rule) or "about Grade 1"? Rec. Level for families, ≈ Grade
   on her card only.
2. Ways forward point to held Learn pages: fine for her own families by address? Rec. yes for the studio build; the
   public version waits for the chapters to open.
3. Lesson 1 for the preview: Level book Beginner Room 1, or the Level 0 song book's lesson 1? Rec. the Level book room
   now (it exists as a picture page); the song book when its lesson 1 is ready.
4. The recording: not in the first build. Rec. decide after Term 1's first enquiries.
