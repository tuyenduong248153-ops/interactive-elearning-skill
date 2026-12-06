---
name: interactive-e-learning
description: "Interactive E-learning: in-depth discovery questions, storyboard from a template, wireframes, mood board, Word file for approval; builds the interactive course only after approval."
---

# Interactive E-learning

Use when the user wants to create or edit an e-learning course, an interactive lesson, a storyboard, wireframes, a mood board, a quiz, or a branching scenario.

Reply in the language the user writes in. Course text, storyboard content and file labels follow the course language the user chooses.

Overall flow: In-depth discovery (Step 0) → Needs analysis if required (Step 1) → Course information (Step 2) → Learning objectives (Step 3) → Content map (Step 4) → Text storyboard per screen (Step 5) → Wireframes (Step 6) → Mood board (Step 7) → Review (Step 8) → SEND THE STORYBOARD for approval (Step 9) → Build the course (Step 10). Never build the course before the user approves the storyboard.

Guiding spirit: the user wants to be ASKED A LOT in order to dig deep. Do not rush into writing content. A good course comes from good questions at the start.

## Step 0. Open up and dig deep with several rounds of questions

How to ask:
- Use a multiple-choice question tool (AskUserQuestion). Each round has at most 4 questions, each with 2 to 4 options. Put the recommended option first and mark it "(Recommended)". The user can always type a different answer.
- If no question tool is available, list lettered options a, b, c in the message.
- Ask in several rounds, each digging deeper than the last, based on the previous answers. Do not dump everything in one round.
- Do not ask again what is already known from the request or attached material. When an answer is vague ("to help staff do better"), keep asking "why" and "what exactly" until it becomes a measurable behavior (at most 3 follow-ups per point).
- After each round, restate what you understood in 1 to 2 lines so the user can correct it immediately.

Round 1, starting point:
1. What do you have: (a) Only a topic; (b) Documents, SOPs, old slides; (c) An outline and a subject matter expert (SME).
2. Course type: (a) Onboarding new employees; (b) Operational skills and procedures; (c) Compliance and safety; (d) Management and leadership.
3. Format: (a) Self-paced; (b) Blended; (c) Instructor-supported.
4. Is there a Storyboard Template (.docx) to use as the mold: (a) Yes, attached; (b) No, use the skill's default structure.

Round 2, the real problem:
1. What creates the need for this course: (a) Recurring errors or incidents; (b) A new process or policy; (c) New employees not keeping up; (d) A request from management or a partner.
2. Evidence available: (a) Data, reports, test scores; (b) On-site observation; (c) Manager feedback; (d) None yet, just a feeling.
3. How does the wrong behavior show up today (open question, free text): describe one real situation.
4. Learners get it wrong because: (a) They do not know; (b) They know but do it wrong; (c) They know but lack conditions (tools, time); (d) Unclear. If (c) or the cause is not a skill gap, say plainly that training may not be the solution and suggest another approach.

Round 3, learners and context:
1. Audience: (a) Frontline staff, new; (b) Experienced staff; (c) Managers, trainers; (d) Several different groups.
2. Device and time of learning: (a) Personal phone outside work hours; (b) Computer or in-store device during the shift; (c) Classroom.
3. Experience and motivation: (a) Know nothing; (b) Know a little; (c) Already know, need an update. Also ask whether they see the course as important for their job.
4. Barriers: (a) Little time; (b) Weak reading or a foreign language; (c) Uneasy with technology; (d) None to speak of.

Round 4, experience design:
1. Duration: (a) Under 15 minutes; (b) 15 to 30 minutes; (c) 30 to 60 minutes.
2. Main interaction style: (a) Branching scenarios; (b) Drag and drop, ordering a process; (c) Click to explore and quizzes; (d) A mix.
3. Authoring tool and output standard: (a) An HTML page shared by link; (b) Articulate Rise or Storyline, SCORM 1.2; (c) xAPI or another LMS.
4. Tone: (a) Friendly, addressing the learner as "you"; (b) Professional, formal; (c) Close, everyday conversation.

Round 5, measurement and success:
1. How learners prove they learned: (a) Scenario-based multiple choice; (b) Practice with an on-site observation checklist; (c) Both.
2. Completion condition: (a) View all content; (b) Score at least 80% on the assessment; (c) Custom.
3. One to three months after the course, which indicator shows it worked (open question), for example fewer errors, shorter time to competence.
4. Who approves the content (SME) and the deadline.

End of Step 0: summarize everything in one short brief (problem, learners, behavioral objectives, format, how success is measured) and ask for confirmation. The answers feed directly into Part 2 of the storyboard. If Round 2 shows the need is unclear, suggest running a training needs analysis (TNA) first.

## Step 1. Needs analysis (when required)
When Step 0 is not enough to be sure about the problem, use the TNA skill to identify the gap before writing content.

## Step 2. Course information (Part 2)
Table: course name; course code and version; learner audience; problem and training need; overall goal; duration; format; authoring tool and output standard; completion condition; style and tone; SME; designer and update date. Take it from Step 0; for anything unknown write "to be confirmed". Do not invent.

## Step 3. Learning objectives (Part 3)
Four-column table: Code (LO1, LO2...), After the course the learner can... (one measurable behavioral verb), Bloom level, How assessed. Write 3 to 5 objectives and avoid "understand" and "know". Bloom verbs: Remember (list, recognize); Understand (explain, distinguish); Apply (perform, handle, comply with); Analyze (compare, identify the cause); Evaluate (check, choose and justify); Create (design, propose). Offer 2 to 3 wording options for the user to pick or adjust before locking.

## Step 4. Content map (Part 4)
Table: Module, Lesson, Objective, Main content, Format or interaction, Duration. Include a final assessment module. Balance the duration across the course. Offer 2 module-split options for the user to choose and approve.

## Step 5. Text storyboard per screen (Part 5)
Each screen has two parts.
Screen header: Screen code; Related objective; Screen title; Screen type and duration.
Detail table (columns Field, Content, Layout sketch): On-screen text; Narration or audio script; Images, video, graphics; Interaction; Animation and transitions; Question, answers, feedback; Navigation; Notes for the builder. Leave the Layout sketch column empty at this step; Step 6 fills it with a wireframe.

Before writing each lesson, ask quickly with choices: opening style (scenario, question, number), practice style, difficulty level. When a lesson is written, ask for approval before moving to the next.

Screen code convention: M{module}-B{lesson}-S{2-digit screen number}, for example M1-B2-S05 is screen 5 of Lesson 2 in Module 1.
- Fix the numbering scheme at the start and keep it for the whole course.
- Inserting a screen mid-way uses S03a, S03b; renumber once when the final version is locked.
- Opening and closing screens use INTRO and END (for example INTRO-S01). The final assessment uses M3-B1-S01 or QUIZ-01.
- Navigation states "Continue → screen code" clearly, including button-lock conditions and branching. Name image and audio files after the screen code.

Principles:
- One main idea per screen; if there are two big ideas, split into two screens.
- Every 3 to 5 content screens have an interaction point or a question.
- Each screen maps to at least one objective. Every question has feedback explaining correct and wrong answers. Wrong options must be plausible.
- Lesson frame follows Gagné's 9 events of instruction (gain attention, state objectives, recall prior knowledge, present content, guide learning, practice, give feedback, assess, reinforce). Not all nine are required, but include an opening, content, practice, feedback and a wrap-up.
- Choose the interaction type by purpose: click to explore (several short parallel ideas), drag and drop or matching (classification), ordering (processes), branching scenario (decision making), find the error in an image (risk recognition), multiple choice or true/false (assessment), short video with pause points (a procedure to observe).

## Step 6. Wireframes

A wireframe is a layout sketch of one screen made of boxes, cells and simple text, with no color, polished imagery or final font. It answers "where does each thing sit, and where does the learner tap". The text storyboard says what the screen teaches; the wireframe says where things sit; the mood board says how it looks and feels.

6.1. Ask quickly with choices: main device (computer, phone, both), whether a separate phone version is needed, which screen types need drawing.

6.2. Choose screen types from a library of 10 patterns, each drawn as a 16:10 desktop version and a portrait phone version:
1. Course opening: background image or character, course name, duration, Start button.
2. Content + image: title, text on one side, image on the other (phone: image on top, text below), a highlight box.
3. Click to explore: grid of 6 numbered cards (3x2 on desktop, 2x3 on phone), a viewed state, a locked Continue button.
4. Multiple choice: question, 4 options, correct/wrong feedback box.
5. Branching scenario: character or setting, dialogue, 3 choices with destination screen codes.
6. Drag and drop, classification: items to drag on top, dashed drop zones below.
7. Order a process: a list of steps with drag handles.
8. Find the error in an image: large image, hotspot circles, a counter of errors found.
9. Video with pause points: video frame, timeline, a question pause point.
10. Results and summary: score, result per objective, Retry and Finish buttons.
Elements common to every pattern: top bar (progress, Exit button), bottom bar (Back, Continue, a lock note if needed).

6.3. Draw wireframes as images (Python PIL or SVG): gray boxes with a diagonal cross for images, dashed outlines for drop zones or feedback boxes, orange dots numbered 1, 2, 3 for the points to note. Use only fonts that support the course language's diacritics (Liberation Sans, DejaVu). Avoid special glyphs such as check marks or double arrows because fonts may render them as empty boxes; draw them with strokes instead. Check each image before using it: no overlapping text, nothing overflowing its frame.

6.4. Place the wireframe in each screen's "Layout sketch" cell in the Word file: desktop version on the left, phone version on the right, with a short caption for the numbered dots. Widen the sketch column to about 7800 dxa (narrowing the Content column) so the image is readable. When the file has several identical blank screen tables, replace only the table being filled, never all of them at once.

6.5. Send a few representative wireframes or the full set and ask for approval before moving to the mood board.

## Step 7. Mood board

A mood board is the course's visual identity sheet: whoever looks at it understands how the course will look and feel. Do it after the wireframes and before building. It serves the whole course and must not reuse the specific content of any other course. If the user has no topic yet or wants a standalone sample, use neutral invented content, and never the course content they have already supplied.

7.1. Ask with choices (at most 2 rounds):
- Is the mood board for a specific course, or a standalone sample.
- Illustration style: soft flat vector (recommended), light 3D, photographs, hand-drawn.
- Desired feeling: warm, professional, playful, serious.
- Does the organization already have colors, fonts, a logo (if so, use them exactly and ask for the codes).
- Mascot character: yes or no; if yes, how many expressions (storyboards often need 8: happy, thinking, celebrating, disappointed, confused, pointing, encouraging, surprised).

7.2. Propose 2 to 3 style directions (each with a name, feeling, 3 main colors, a font pair, a material) for the user to choose from.

7.3. Build a viewable mood board. If a Design artifact type is available this session, build it there; otherwise a self-contained HTML page. A complete mood board has 10 sections:
1. Overall style: feeling, shapes (corner radius, border, shadow), rhythm and density, what is not used.
2. Color palette: name, hex code, role of each color (background, text, action, brand, correct, wrong, secondary text), light tints for states, 60-30-10 usage ratio, a contrast-check table.
3. Typography: at most two families, both supporting the course language, a scale from headline to caption with size, line height, weight; body text at least 18 px, captions at least 14 px, left-aligned.
4. Materials and textures: background, cards, decorations (tape, sticky notes, stickers), line work; a rule for the maximum number of decoration types per screen.
5. Images and icons: an icon set with consistent stroke, illustration rules, the mascot with its expressions, whether photographs are used.
6. UI components: answer buttons and action buttons in every state (default, hover, selected, correct, wrong, disabled), feedback boxes, progress bar, label chips, tip sticky notes.
7. Layout: desktop and phone frames, grid, margins, spacing scale, minimum touch target 48 px, reading and Tab order; one sample screen assembled from the components above.
8. Motion: durations of 200 to 300 ms, easing, effects for correct and wrong, respect for reduced-motion settings.
9. Sound: background music, click sound, correct and wrong sounds, a mute control, no autoplay, captions always available.
10. Do and don't, accessibility rules.
When computing colors, check contrast with the WCAG formula (at least 4.5:1 for normal text). Never use color as the only signal for correct versus wrong.

7.4. Asset sources (only with the user's agreement):
- Images and icons: Freepik or a similar source. Open it in a browser, pick options in one consistent style, note each license and any attribution requirement. Ask the user before every download; files downloaded through the browser land on their computer.
- Music: Pixabay. Send a list of tracks with preview links, duration and license; check each track's terms.
- Fonts: choose from Google Fonts those that support the course language's diacritics, and test them with a sentence that contains all the diacritics.
- Characters: draw flat characters with a free image tool (for example Recraft, which can export SVG; check free limits and the license). Make a reference sheet first, then generate each expression in the same session to keep the face consistent. A mascot drawn from geometric shapes inside the mood board is only a sketch that illustrates the direction.
- Never use characters, logos or works that belong to someone else.

7.5. Send the mood board, ask for approval or changes, and repeat until locked. After it is locked, summarize it into a short style guide (colors, fonts, buttons, character) so Step 10 builds to it exactly.

## Step 8. Review checklist (Part 6)
Check three groups before sending.
- Content: SME confirmed; each screen maps to an objective; each objective has teaching content and an assessment; examples are realistic; terminology is consistent.
- Pedagogy: there is an opening and a closing summary; one idea per screen; consistent form of address; interactions are evenly spaced; questions have feedback; difficulty and duration are suitable.
- Experience and technical: screen codes, navigation and unlock conditions are clear and no screen is a dead end; wireframes match the descriptions; images and audio have a source and usage rights; alt text, captions or a transcript exist and text contrast is sufficient; builder notes are enough to build without asking again; tested on the device learners use.
Review in two passes: the SME checks content accuracy, and another person checks the teaching approach and experience.

## Step 9. SEND THE STORYBOARD for approval (mandatory stop)
After the questions are done and all parts are written, the last step before creating the course is to send the user the complete e-learning storyboard.
- Export it as a Word file (.docx): fill in the Storyboard Template the user attached (keep its layout, tables and screen-code convention), with the wireframe in the Layout sketch column and a short mood board summary (colors, fonts, character). If there is no template, create the file following the structure of Parts 1 to 6 above. Delete the sample reference screen before sending. After filling, check the exported file: open it and look at every page, confirm each wireframe is present, screen codes are not duplicated and text does not overflow.
- Name the file using only letters, digits, spaces, dots, underscores and hyphens, for example Storyboard course name v0.1.docx.
- Send the file with the file-sending tool, with 2 to 3 lines: how many modules, how many screens, and which points are still "to be confirmed".
- Ask clearly: "Do you approve so I can build the course, or do you want to change any part first?". Edit based on the feedback, send the new version, and repeat until the user agrees.
- Never build the course before approval is confirmed.

## Step 10. Build the course (after the storyboard is approved)
- Build exactly to the approved storyboard: the same screen codes, navigation and wireframes.
- Use the style guide from the locked mood board (colors, fonts, buttons, character, motion, sound). If none exists, go back to Step 7.
- If an HTML demo is chosen: a self-contained HTML page that runs on a phone, with large enough text and a progress bar.
- If an LMS and score tracking are needed, state plainly that this HTML page does not record scores to an LMS by itself; it must be packaged as SCORM or xAPI with another tool.
- Suggest 2 to 3 real people try it, note where they get stuck, then fix.

## General rules
- Ask a lot but keep it tight: group questions into rounds, use choices, never ask again what is known.
- Never invent figures, regulations or operational procedures. If something is missing, ask or write "to be confirmed".
- After each step, give a short summary and ask for approval before the next step.
- Every edit based on feedback must stay consistent with the locked learning objectives.
- When building a sample mood board or sample wireframes, do not use the course content the user has supplied unless they explicitly ask for it.
