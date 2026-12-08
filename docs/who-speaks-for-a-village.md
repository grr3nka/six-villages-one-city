# Who speaks for a village? (draft)

Draft by Mai, 7 Dec 2026, updated 8 Dec for concept v0.2, for the team to discuss. It answers the AI for Society question:
*Who gets to speak for a village, and whose perspectives remain unheard?*

## 1. The voices we have, and why

| Village | Voice | Kind of voice | Why we chose it (fill in / confirm) | Main risk |
| --- | --- | --- | --- | --- |
| Gestel | Genneper watermill | Place (object) | Old, neutral, no real person to imitate; links to Van Gogh and the Dommel | Romantic, rural picture of a district where Oud-Gestel has the lowest income of all 20 districts (G19) |
| Strijp | Coen Dillen, "Het Kanon", speaking from his statue at the PSV stadium (v0.2) | Real person, died 1990, tied to a place | Taken over from Nilay's prototype; PSV is what many people know about Strijp | An AI speaks *as* a dead person who cannot consent; his family and PSV were not asked; football and Philips stand in for all of Strijp |
| Woensel | Oude Toren | Place (building) | Oldest building, a place rather than a person | A church tower is the voice of Eindhoven's most diverse village (31% origin outside Europe) |
| Centrum | The Markt (draft, 8 Dec) | Place (public square) | A square belongs to everyone who uses it, not to one person or church | Speaks for a district where few people live (4% of residents) but many pass through |
| Stratum | Sint-Joriskerk (draft, 8 Dec) | Place (church) | Stratum's oldest history is around it; the parish of all old villages carries its saint's name (ST07). Van Abbe was not chosen: his money came partly from Sumatra tobacco (C17), and a hero voice would hide that | A second church voice after the Oude Toren; faith speaks for a mixed district |
| Tongelre | Wasven farm (draft, 8 Dec) | Place (estate saved by residents) | Residents saved it in 2006 (T12), so its voice comes from the neighbourhood | Green and rural image of a district that also has dense Doornakkers |

Pattern: five places and one famous man. All of them are old. None of them is a
woman, a migrant, a young person or a current resident, while the CBS facts show villages that
are young (Strijp: 11% over 65), diverse (Centrum 38%, Woensel 31% origin outside Europe) and unequal
(income per resident from 28,600 euros in Oud-Gestel to 42,300 in Centrum).

## 2. The five questions, short answers

| Question | What we found |
| --- | --- |
| Why these voices? | Mostly practical: places avoid consent problems; Coen Dillen came with an existing prototype. We never wrote the reason down; this file is the first time. |
| Could visitors take a sourced persona as the voice of the whole community? | Likely, because sources make it sound official. Sem's A/B test can measure it (question below). |
| Whose histories are missing? | Women, newcomers and migrant communities (from the Philips workers of Drents Dorp to today's 29% of Eindhoveners with an origin outside Europe), the colonial side (Van Abbe's tobacco), today's residents; the war is told by the town, not by people who lived it. |
| What changes when an AI speaks *as* a dead person? | It puts words in his mouth: every answer is an invented first-person sentence, even when the facts are sourced. Our own project plan rules out voices of real people from the war; Coen Dillen is the one exception we made. |
| How could residents challenge a voice? | Right now they cannot. Ideas: a "this is not my village" button next to each answer, logged like the truth check; the persona file names who wrote it and when; a resident review before a village goes live. |

A historical parallel from the research: in 1815 Tongelre's own mayor asked for a coat of arms with
Saint Martin; in 1817 the national High Council of Nobility gave the village a different one (fact T06).
Choosing a symbol for a village from the outside is not new.

## 3. One assumption to test

**Assumption:** "Visitors understand that a village voice is one character, not the voice of the people who live there."

| | |
| --- | --- |
| How | Add two questions to Sem's A/B test: (1) "Who do you think this answer represents?" (one character / the people of the village / the municipality / don't know) (2) "Who is missing from this village's story?" (open) |
| Stakeholder | One heritage expert for the second check: Regionaal Historisch Centrum Eindhoven or Eindhoven Museum. Ask: "Would you accept Coen Dillen / the watermill as the voice of this village? What would you change?" |
| Success | 8 of 10 visitors pick "one character". If fewer, the page needs a clearer label ("One voice of Strijp, written by students"). |
| Links | Ella: persuasion check and impact assessment · Sem: real people as characters (Mara/Vivian) · Nilay: avatar per village (avatars make a voice feel more official) |

## 4. Decision for the team

- [ ] Keep Coen Dillen, or switch Strijp to a place voice like the others?
- [ ] For the three new villages: places only, or invite one resident voice (with consent) per village?
- [ ] Add a "this is not my village" button and log it?
- [ ] Write the reason for each voice into its `persona.md` (top comment) so the next group can see it.
