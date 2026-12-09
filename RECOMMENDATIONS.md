# Recommendations (suggestions, not rules)

Everything here is a suggestion from the project head's planning with Claude. Change anything the group prefers; record the change in `docs/decisions.md` so everyone knows. Items marked **Course requirement** come from the instructor and are not ours to change.

## Course requirements (instructor)
- The analyses are ours; do not paste analyses from the literature (Turnitin; plagiarism gives all members zero).
- Oral presentation of 15 minutes by the whole group; names of all members on the first slide; all slides covered by the group.
- Upload through ODTUClass, never by email, only by the corresponding member.
- Work shared with equal contribution from all members.

## Suggested way of working
1. **One owner per module.** It is easier to explain a module you wrote. Owners and dates are in `docs/modules/README.md` and can be swapped.
2. **Write your own code.** Use `src/datefruit/` for functions and your notebook for the story. The reference values in each brief are only a check: if your number differs, find out why and note it in `docs/decisions.md`.
3. **Short code.** Code the author can explain in two minutes is easier to defend in the oral part.
4. **Git.** Pull before you start, commit small, push at the end of a session. Working on `master` is simplest for three people; use a branch if you want to try something risky.
5. **Each figure and table** is easier to present when followed by three short lines: Observation, Statistical evidence, Conclusion.
6. **Seed.** `config.SEED = 467` for anything random, so results repeat.
7. **Data.** Keep `data/raw/` untouched. Write cleaned data only from module 01.
8. **Review.** Before the freeze the project head reruns each module and compares with the reference values; each owner explains their module to the group in about 2 minutes.
9. **Numbers on slides.** It helps to keep `presentation/number_trace.csv`: slide, number, file or notebook cell it came from.
10. **AI tools.** If you use an assistant, give it the module brief and name the file it may edit. You answer for every line in the oral part. The guideline does not ask you to declare AI use; the STAT411 guideline did, so ask the assistant if the instructor wants it here.
