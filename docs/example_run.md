# Worked examples

Real output of `python -m backstory demo`, not edited.

## 1. A date that clashes with the novel

Labelled **contradict** by the organisers. In the novel Faria says he has been in the Château d’If since 1811.

**Novel:** The Count of Monte Cristo  
**Character:** Faria

> Suspected again in 1815, he was re-arrested and shipped to the Château d’If, this time for life.

**Step 1. Split into claims**

1. Suspected again in 1815, he was re-arrested and shipped to the Château d’If, this time for life.

**Step 2. Retrieve passages about Faria**

- **[1]** chapter 16: The stranger smiled a melancholy smile. “Then listen,” said he. “I am the Abbé Faria, and have been imprisoned as you know in this Château d’If since the year 1811; previously to which I had been confined for three years in the fortress of Fenestrelle. In the year 1811 I was transferred to Piedmont in France.
- **[2]** chapter 16: “Are you not,” he asked, “the priest who here in the Château d’If is generally thought to be—ill? “Mad, you mean, don’t you? “I did not like to say so,” answered Dantès, smiling. “Well, then,” resumed Faria with a bitter smile, “let me answer your question in full, by acknowledging that I am the poor mad prisoner of the Château d’If, for many years permitted to amuse the different visitors with what is said to be my insanity; and, in all probability, I should be promoted to the honor of making sport for the children, if such innocent beings could be found in an abode devoted like this to suffering and despair.
- **[3]** chapter 16: Dantès gazed with admiration, but he had some difficulty in believing. Faria saw this. “When you pay me a visit in my cell, my young friend,” said he, “I will show you an entire work, the fruits of the thoughts and reflections of my whole life; many of them meditated over in the shades of the Colosseum at Rome, at the foot of St Mark’s column at Venice, and on the borders of the Arno at Florence, little imagining at the time that they would be arranged in order within the walls of the Château d’If. The work I speak of is called _A Treatise on the Possibility of a General Monarchy in Italy_, and will make one large quarto volume.
- **[4]** chapter 20: The Cemetery of the Château d’If On the bed, at full length, and faintly illuminated by the pale light that came from the window, lay a sack of canvas, and under its rude folds was stretched a long and stiffened form; it was Faria’s last winding-sheet,—a winding-sheet which, as the turnkey said, cost so little. Everything was in readiness. A barrier had been placed between Dantès and his old friend. No longer could Edmond look into those wide-open eyes which had seemed to be penetrating the mysteries of death; no longer could he clasp the hand which had done so much to make his existence blessed.
- **[5]** chapter 21: At this moment he saw the light of Planier, gleaming in front of him like a star. By leaving this light on the right, he kept the Island of Tiboulen a little on the left; by turning to the left, therefore, he would find it. But, as we have said, it was at least a league from the Château d’If to this island. Often in prison Faria had said to him, when he saw him idle and inactive: “Dantès, you must not give way to this listlessness; you will be drowned if you seek to escape, and your strength has not been properly exercised and prepared for exertion.
- **[6]** chapter 25: One fine morning, then, his yacht, followed by the little fishing-boat, boldly entered the port of Marseilles, and anchored exactly opposite the spot from whence, on the never-to-be-forgotten night of his departure for the Château d’If, he had been put on board the boat destined to convey him thither. 0315m Still Dantès could not view without a shudder the approach of a gendarme who accompanied the officers deputed to demand his bill of health ere the yacht was permitted to hold communication with the shore; but with that perfect self-possession he had acquired during his acquaintance with Faria, Dantès coolly presented an English passport he had obtained from Leghorn, and as this gave him a standing which a French passport would not have afforded, he was informed that there existed no obstacle to his immediate debarkation. The first person to attract the attention of Dantès, as he landed on the Canebière, was one of the crew belonging to the _Pharaon_. Edmond welcomed the meeting with this fellow—who had been one of his own sailors—as a sure means of testing the extent of the change which time had worked in his own appearance. Going straight towards him, he propounded a variety of questions on different subjects, carefully watching the man’s countenance as he did so; but not a word or look implied that he had the slightest idea of ever having seen before the person with whom he was then conversing.
- **[7]** chapter 28: “Well, sir, I was educated at Rome by a poor devil of an abbé, who disappeared suddenly. I have since learned that he was confined in the Château d’If, and I should like to learn some particulars of his death. “What was his name? “The Abbé Faria.
- **[8]** chapter 28: And they both entered M de Boville’s study. Everything was here arranged in perfect order; each register had its number, each file of papers its place. The inspector begged the Englishman to seat himself in an armchair, and placed before him the register and documents relative to the Château d’If, giving him all the time he desired for the examination, while De Boville seated himself in a corner, and began to read his newspaper. The Englishman easily found the entries relative to the Abbé Faria; but it seemed that the history which the inspector had related interested him greatly, for after having perused the first documents he turned over the leaves until he reached the deposition respecting Edmond Dantès.

**Step 3. The LLM judges the backstory, with and without those passages**

Raw P(contradicts): 0.227 with, 0.518 without. Calibrated: **0.743** (0.5 or more means contradicts)

**Verdict: CONTRADICTS**

**Step 4. The LLM's stated reason** (written after the verdict; may itself be wrong)

> The backstory contradicts the novel. Passage [1] states Faria was imprisoned in the Château d’If since 1811, but the backstory claims he was re-arrested in 1815, which would mean he was already there in 1811, contradicting his own account. Passage [7] confirms Faria was imprisoned in the Château d’If before 1815, as the narrator learns of his imprisonment from 1815 onward.

## 2. An invented childhood that fits

Labelled **consistent** by the organisers.

**Novel:** In Search of the Castaways  
**Character:** Thalcave

> Thalcave’s people faded as colonists advanced; his father, last of the tribal guides, knew the pampas geography and animal ways, while his mother died giving birth. Boyhood was spent roaming the plains with his father, learning to track, tame horses and steer by the stars.

**Step 1. Split into claims**

1. Thalcave’s people faded as colonists advanced
2. his father, last of the tribal guides, knew the pampas geography and animal ways, while his mother died giving birth.
3. Boyhood was spent roaming the plains with his father, learning to track, tame horses and steer by the stars.

**Step 2. Retrieve passages about Thalcave**

- **[1]** chapter 16: Thalcave watched these manoeuvres without showing whether he comprehended or not. The lesson in geography lasted more than half an hour. At last Paganel ceased, wiped his face, which was wet with perspiration, and looked at the Patagonian. "Did he understand?" inquired Glenarvan.
- **[2]** chapter 17: Thalcave, for his part, scarcely enjoyed meeting in his journey the wandering Indians of the plains. He considered them plunderers and robbers, and only sought to avoid them. According to his orders, the little party collected together, and made ready their fire-arms. It was necessary to be prepared for any emergency.
- **[3]** chapter 18: Well, I think one must be very young to love his father well. "And old to reverence him, my child," replied Glenarvan, quite moved by the words that came from this young heart. During this conversation, their horses had relaxed their pace and fallen behind the other; but Thalcave called them, and they resumed their former gait. It was soon evident, however, that, with the exception of Thaouka, the horses could not long maintain this speed.
- **[4]** chapter 18: It was very fat, and would be an excellent dish, as the Patagonian said; while Robert was proud of his success. As for Thalcave, he showed his companions a "nandou" hunt. This bird, peculiar to the Pampas, is a kind of ostrich, whose swiftness is marvelous. The Indian did not try to decoy so nimble an animal, but urged his horse to a gallop, straight towards the bird, so as to overtake it at once, for, if the first attack should fail, the nandou would soon fatigue both horse and rider with its giddy backward and forward movements.
- **[5]** chapter 20: According to Thalcave's orders, they advanced in close ranks, and at evening encamped in a spacious abandoned rancho, where the chief Catriel generally assembled his bands of natives. From an examination of the ground and the absence of fresh tracks, the Patagonian knew that it had not been occupied for a long time. The next morning Glenarvan and his companions found themselves again on the plain. The first estancias (vast establishments for raising cattle), which border upon the Tandil, were descried; but Thalcave resolved not to stop, but to keep straight on to Fort Independence, where he wished to obtain information, especially concerning the singular condition of this abandoned country.
- **[6]** chapter 20: Their flocks are perhaps even more numerous than those which fed on the plains of Mesopotamia; but the family element is wanting, and the owners of the great folds of the Pampas have little to recommend themselves or their manner of life. Paganel explained all these particulars to his companions, and even succeeded in interesting the major. Thalcave, meanwhile, hastened their progress, as he wished to arrive that evening at Fort Independence. The horses, urged on by their masters, and following the example of Thaouka, dashed through the tall grass.
- **[7]** chapter 22: The dikes of the great rivers had evidently given way, and perhaps the waters of the Colorado and Rio Negro were now mingling in a common stream. The wall of water descried by Thalcave advanced with the speed of a race-horse. The travelers fled before it like a cloud driven by the storm. Their eyes sought in vain a place of refuge.
- **[8]** chapter 26: "No," replied Thalcave, gently. "Here is Thaouka, and there are the Pampas!" he added, indicating with a sweep of his hand the vast expanse of the plains. It was clear that the Indian would never leave the prairies, where the bones of his fathers whitened. Glenarvan knew the strong attachment of these children of the desert to their native country.

**Step 3. The LLM judges the backstory, with and without those passages**

Raw P(contradicts): 0.007 with, 0.000 without. Calibrated: **0.359** (0.5 or more means contradicts)

**Verdict: CONSISTENT**

**Step 4. The LLM's stated reason** (written after the verdict; may itself be wrong)

> The backstory is consistent with the novel. Passage [2] shows Thalcave's familiarity with Patagonian plains and his view of the Indians, aligning with his upbringing there. Passage [4] confirms his skill in tracking and riding, matching his boyhood training. Passage [8] supports his deep connection to the Pampas, reflecting his heritage and loyalty to the land.

## 3. A new backstory the model misses

Written for this demo, not from the dataset. The right answer is **contradicts**: in the novel Paganel boards the *Duncan* by mistake, believing it is the *Scotia* bound for Calcutta. The search found the scene but not the lines that say so, and the model then explained away the clash.

**Novel:** In Search of the Castaways  
**Character:** Jacques Paganel

> Paganel had planned for months to sail to Patagonia, and he boarded the Duncan on purpose after studying Lord Glenarvan’s route.

**Step 1. Split into claims**

1. Paganel had planned for months to sail to Patagonia, and he boarded the Duncan on purpose after studying Lord Glenarvan’s route.

**Step 2. Retrieve passages about Jacques Paganel**

- **[1]** chapter 7: "Well," said Glenarvan, "he can do so now, if he pleases, at our first landing. At this moment Paganel, woeful and humble, reappeared on deck, after convincing himself that his baggage was on board. He kept repeating those fatal words: "The Duncan! the Duncan! He could find no others in his vocabulary.
- **[2]** chapter 7: He went to and fro, examining the rigging of the yacht, and questioning the mute horizon of the open sea. At last he returned to Lord Glenarvan. [Illustration] "And this Duncan is going----?" he asked. "To America, Monsieur Paganel. "And where especially?
- **[3]** chapter 7: Now, since this is a pleasure voyage----" The negative reception that met Paganel's proposal did not permit him to develop it. He paused. "Monsieur Paganel," said Lady Helena at length, "if this were only a pleasure voyage, I would answer: 'Let us all go to India,' and Lord Glenarvan would not disapprove. But the Duncan is going to recover some shipwrecked sailors, abandoned on the coast of Patagonia; and she cannot change so humane a course.
- **[4]** chapter 9: He was particularly interested in this young girl; and this feeling he concealed so well, that, except Miss Grant and himself, no one on board the Duncan had perceived it. As for the learned geographer, he was probably the happiest man in the southern hemisphere. He passed his time in studying the maps with which he covered the cabin-table; and then followed daily discussions with Mr Olbinett, so that he could scarcely set the table. But Paganel had all the passengers on his side except the major, who was very indifferent to geographical questions, especially at dinner-time.
- **[5]** chapter 9: In the meantime the Duncan was proceeding at a remarkable rate. She cut the Tropic of Capricorn, and her prow was headed toward the strait of the celebrated geographer. Now and then the low shores of Patagonia were seen, but like an almost invisible line on the horizon. They sailed along the coast for more than ten miles, but Paganel's famous telescope gave him only a vague idea of these American shores.
- **[6]** chapter 10: In the former, after ascertaining his situation, we will join the Duncan on the eastern coast, sail to Buenos Ayres, and with a detachment, organized by the major, can overcome all the Indians of the Argentine Plains. "Yes, yes, your lordship," answered Captain Mangles; "and I will add that this passage of the continent will be without peril. "Without peril, or fatigue," continued Paganel. "How many have already accomplished it who had scarcely our means for success, and whose courage was not sustained by the grandeur of the undertaking!
- **[7]** chapter 10: "And he will help us, madam," answered Jacques Paganel; "for, I assure you, we shall help ourselves. "Forward!" shouted Captain Mangles to his engineer. "_En route_!" returned Glenarvan; and at the same instant that the travelers, giving reins to their animals, followed the road along the shore, the Duncan started again at full speed on the highway of the ocean.
- **[8]** chapter 27: Glenarvan explained that the shipwreck had not taken place on the shores either of the Pacific or the Atlantic, and that, consequently, the document had been wrongly interpreted so far as Patagonia was concerned; that Paganel, by a sudden inspiration, had discovered the mistake and proved that they had been following a false trail. The geographer was accordingly asked to explain the French document, which he did to the satisfaction of every one. When he had finished his demonstration, Glenarvan announced that the Duncan would immediately set sail for Australia. The major, however, before the order was given, asked permission to make a single remark.

**Step 3. The LLM judges the backstory, with and without those passages**

Raw P(contradicts): 0.012 with, 0.000 without. Calibrated: **0.432** (0.5 or more means contradicts)

**Verdict: CONSISTENT**

**Step 4. The LLM's stated reason** (written after the verdict; may itself be wrong)

> The backstory is consistent with the novel. Passage [1] shows Paganel on board the Duncan, and [2] and [3] reveal his interest in the voyage's destination, including Patagonia. Passage [6] and [7] confirm his involvement in planning the journey and his knowledge of the route, supporting the idea he had studied Glenarvan’s plans beforehand.

## 4. A labelled case the model gets wrong

Labelled **contradict** by the organisers.

**Novel:** In Search of the Castaways  
**Character:** Kai-Koumou

> At eighteen, on the run in Tasmania, he met the escaped convict Ayrton hiding in the bush; the two fugitives pooled their languages and survival skills, raided together for ransom and forged a brotherhood laced with mutual wariness.

**Step 1. Split into claims**

1. At eighteen, on the run in Tasmania, he met the escaped convict Ayrton hiding in the bush
2. the two fugitives pooled their languages and survival skills, raided together for ransom and forged a brotherhood laced with mutual wariness.

**Step 2. Retrieve passages about Kai-Koumou**

- **[1]** chapter 48: Kai-Koumou gazed at him coldly without answering. "Say, what do you expect to do with us?" continued Glenarvan. The chief's eyes blazed with a sudden light, and in a stern voice he replied: "To exchange you, if your friends will ransom you; to kill you, if they refuse. Glenarvan asked no more, but hope returned to his heart.
- **[2]** chapter 48: He was, therefore, quite resigned to his lot, and traced on his map the course of the Waikato across the plains and valleys of the province. Lady Helena and Mary Grant, suppressing their terror, conversed in low tones with Glenarvan, and the most skillful physiognomist could not have detected on their faces the anxiety of their hearts. The Waikato River is worshiped by the natives, as Paganel knew, and English and German naturalists have never ascended beyond its junction with the Waipa. Whither did Kai-Koumou intend to take his captives?
- **[3]** chapter 48: Fires blazed beneath the trees. A chief, equal in rank to Kai-Koumou, advanced with measured pace, and, rubbing his nose against that of the latter, saluted him cordially. The prisoners were stationed in the centre of the encampment, and guarded with extreme vigilance. The next morning the ascent of the Waikato was resumed.
- **[4]** chapter 49: The prisoners were helpless, abandoned to the mercy of the vengeful Maoris, and in that wild part of the island to which Christianity has never penetrated. Kai-Koumou, leaving the waters of the Waikato, passed through the little creek which served as an outlet to the river, doubled a sharp promontory, and landed on the eastern border of the lake, at the base of the first slopes of Mount Manga. A quarter of a mile distant, on a buttress of the mountain, appeared a "pah," a Maori fortification, situated in an impregnable position. The prisoners were taken ashore, with their hands and feet free, and conducted thither by the warriors.
- **[5]** chapter 49: "Listen," continued Kai-Koumou. "Tohonga, the high-priest of Nouï-Atoua, has fallen into the hands of your brothers. He is prisoner of the Pakekas (Europeans). Our god commands us to ransom his life.
- **[6]** chapter 50: No native was seen; only the sentinels guarded in turn at the door of their prison. But on the third day the huts were opened. The savages, men, women, and children, to the number of several hundreds, assembled in the pah, silent and calm. Kai-Koumou came out of his house, and, surrounded by the principal warriors of his tribe, took his place on a mound several feet high in the centre of the fortification.
- **[7]** chapter 50: The crowd opened, and a warrior, dripping with sweat and overcome with fatigue, appeared. As soon as Kai-Koumou perceived him, he said in English, evidently that he might be understood by the captives: "You come from the camp of the pale-faces? "Yes," replied the Maori. "You saw the prisoner, our Tohonga?
- **[8]** chapter 53: But if Kai-Koumou was outwitted, they believed themselves safe from all the savages of New Zealand. A whole day must pass before the decisive attempt could be made, and they employed their time in arranging a plan of escape. Paganel had preserved his map of New Zealand, and could therefore search out the safest routes. After some discussion, the fugitives resolved to proceed eastward towards the Bay of Plenty.

**Step 3. The LLM judges the backstory, with and without those passages**

Raw P(contradicts): 0.003 with, 0.000 without. Calibrated: **0.369** (0.5 or more means contradicts)

**Verdict: CONSISTENT**

**Step 4. The LLM's stated reason** (written after the verdict; may itself be wrong)

> The backstory is consistent with the novel. Passage [5] shows Kai-Koumou has a religious motive tied to ransoming a prisoner, which aligns with his actions in the backstory. Passage [4] and [7] confirm he takes captives and communicates in English, supporting the idea he had learned from a fellow fugitive like Ayrton. Passage [8] shows he plans an escape, which could be informed by his past experiences with Ayrton.
