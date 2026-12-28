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
- **[3]** chapter 19: Faria, as we have said, without having recovered the use of his hand and foot, had regained all the clearness of his understanding, and had gradually, besides the moral instructions we have detailed, taught his youthful companion the patient and sublime duty of a prisoner, who learns to make something from nothing. They were thus perpetually employed,—Faria, that he might not see himself grow old; Dantès, for fear of recalling the almost extinct past which now only floated in his memory like a distant light wandering in the night. So life went on for them as it does for those who are not victims of misfortune and whose activities glide along mechanically and tranquilly beneath the eye of Providence. But beneath this superficial calm there were in the heart of the young man, and perhaps in that of the old man, many repressed desires, many stifled sighs, which found vent when Faria was left alone, and when Edmond returned to his cell.
- **[4]** chapter 20: The Cemetery of the Château d’If On the bed, at full length, and faintly illuminated by the pale light that came from the window, lay a sack of canvas, and under its rude folds was stretched a long and stiffened form; it was Faria’s last winding-sheet,—a winding-sheet which, as the turnkey said, cost so little. Everything was in readiness. A barrier had been placed between Dantès and his old friend. No longer could Edmond look into those wide-open eyes which had seemed to be penetrating the mysteries of death; no longer could he clasp the hand which had done so much to make his existence blessed.
- **[5]** chapter 21: At this moment he saw the light of Planier, gleaming in front of him like a star. By leaving this light on the right, he kept the Island of Tiboulen a little on the left; by turning to the left, therefore, he would find it. But, as we have said, it was at least a league from the Château d’If to this island. Often in prison Faria had said to him, when he saw him idle and inactive: “Dantès, you must not give way to this listlessness; you will be drowned if you seek to escape, and your strength has not been properly exercised and prepared for exertion.
- **[6]** chapter 25: One fine morning, then, his yacht, followed by the little fishing-boat, boldly entered the port of Marseilles, and anchored exactly opposite the spot from whence, on the never-to-be-forgotten night of his departure for the Château d’If, he had been put on board the boat destined to convey him thither. 0315m Still Dantès could not view without a shudder the approach of a gendarme who accompanied the officers deputed to demand his bill of health ere the yacht was permitted to hold communication with the shore; but with that perfect self-possession he had acquired during his acquaintance with Faria, Dantès coolly presented an English passport he had obtained from Leghorn, and as this gave him a standing which a French passport would not have afforded, he was informed that there existed no obstacle to his immediate debarkation. The first person to attract the attention of Dantès, as he landed on the Canebière, was one of the crew belonging to the _Pharaon_. Edmond welcomed the meeting with this fellow—who had been one of his own sailors—as a sure means of testing the extent of the change which time had worked in his own appearance. Going straight towards him, he propounded a variety of questions on different subjects, carefully watching the man’s countenance as he did so; but not a word or look implied that he had the slightest idea of ever having seen before the person with whom he was then conversing.
- **[7]** chapter 28: “Well, sir, I was educated at Rome by a poor devil of an abbé, who disappeared suddenly. I have since learned that he was confined in the Château d’If, and I should like to learn some particulars of his death. “What was his name? “The Abbé Faria.
- **[8]** chapter 113: “This dungeon,” said the concierge, “was, it appears, some time ago occupied by a very dangerous prisoner, the more so since he was full of industry. Another person was confined in the Château at the same time, but he was not wicked, he was only a poor mad priest. “Ah, indeed?—mad!” repeated Monte Cristo; “and what was his mania? “He offered millions to anyone who would set him at liberty.

**Step 3. The LLM judges the backstory against those passages**

Raw P(contradicts): 0.0578. Calibrated: **0.655** (0.5 or more means contradicts)

**Verdict: CONTRADICTS**

**Step 4. The LLM's stated reason** (written after the verdict; may itself be wrong)

> The backstory contradicts the novel because Faria states he was already imprisoned in the Château d’If since 1811 [1]. Therefore, he could not have been re-arrested and shipped there in 1815.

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

- **[1]** chapter 16: His brown color indicated a sound, spirited and courageous beast. He had a small and elegantly poised head, widely opening nostrils, a fiery eye, large hams, swelling withers, broad breast, long pasterns, in short, all the qualities that constitute strength and suppleness. The major, like a perfect horseman, admired unreservedly this specimen of the horses of the plains. This beautiful creature was called Thaouka, which means "bird" in the Patagonian language, and he justly merited this appellation. [Sidenote: A FRESH START.] When Thalcave was in the saddle, the horse pranced with spirited grace, and the Patagonian, a skillful rider, was magnificent to behold.
- **[2]** chapter 16: Thalcave watched these manoeuvres without showing whether he comprehended or not. The lesson in geography lasted more than half an hour. At last Paganel ceased, wiped his face, which was wet with perspiration, and looked at the Patagonian. "Did he understand?" inquired Glenarvan.
- **[3]** chapter 18: Well, I think one must be very young to love his father well. "And old to reverence him, my child," replied Glenarvan, quite moved by the words that came from this young heart. During this conversation, their horses had relaxed their pace and fallen behind the other; but Thalcave called them, and they resumed their former gait. It was soon evident, however, that, with the exception of Thaouka, the horses could not long maintain this speed.
- **[4]** chapter 18: It was very fat, and would be an excellent dish, as the Patagonian said; while Robert was proud of his success. As for Thalcave, he showed his companions a "nandou" hunt. This bird, peculiar to the Pampas, is a kind of ostrich, whose swiftness is marvelous. The Indian did not try to decoy so nimble an animal, but urged his horse to a gallop, straight towards the bird, so as to overtake it at once, for, if the first attack should fail, the nandou would soon fatigue both horse and rider with its giddy backward and forward movements.
- **[5]** chapter 20: According to Thalcave's orders, they advanced in close ranks, and at evening encamped in a spacious abandoned rancho, where the chief Catriel generally assembled his bands of natives. From an examination of the ground and the absence of fresh tracks, the Patagonian knew that it had not been occupied for a long time. The next morning Glenarvan and his companions found themselves again on the plain. The first estancias (vast establishments for raising cattle), which border upon the Tandil, were descried; but Thalcave resolved not to stop, but to keep straight on to Fort Independence, where he wished to obtain information, especially concerning the singular condition of this abandoned country.
- **[6]** chapter 20: Their flocks are perhaps even more numerous than those which fed on the plains of Mesopotamia; but the family element is wanting, and the owners of the great folds of the Pampas have little to recommend themselves or their manner of life. Paganel explained all these particulars to his companions, and even succeeded in interesting the major. Thalcave, meanwhile, hastened their progress, as he wished to arrive that evening at Fort Independence. The horses, urged on by their masters, and following the example of Thaouka, dashed through the tall grass.
- **[7]** chapter 22: The dikes of the great rivers had evidently given way, and perhaps the waters of the Colorado and Rio Negro were now mingling in a common stream. The wall of water descried by Thalcave advanced with the speed of a race-horse. The travelers fled before it like a cloud driven by the storm. Their eyes sought in vain a place of refuge.
- **[8]** chapter 26: "No," replied Thalcave, gently. "Here is Thaouka, and there are the Pampas!" he added, indicating with a sweep of his hand the vast expanse of the plains. It was clear that the Indian would never leave the prairies, where the bones of his fathers whitened. Glenarvan knew the strong attachment of these children of the desert to their native country.

**Step 3. The LLM judges the backstory against those passages**

Raw P(contradicts): 7.9e-08. Calibrated: **0.377** (0.5 or more means contradicts)

**Verdict: CONSISTENT**

**Step 4. The LLM's stated reason** (written after the verdict; may itself be wrong)

> The backstory is consistent with the novel. Thalcave is shown to be a skillful rider and guide who possesses expert knowledge of the Pampas' geography, animals, and hunting techniques [1, 4, 5]. His deep "strong attachment" to the plains and the "bones of his fathers" [8] supports a childhood spent roaming the land. The novel does not mention his parents' specific fates or his childhood education, so these details do not contradict the text.

## 3. Right answer, but only just, and for poor reasons

Written for this demo, not from the dataset. The right answer is **contradicts**: in the novel Paganel boards the *Duncan* by mistake, believing it is the *Scotia* bound for Calcutta. The search found the scene but not the lines that say so. The score lands almost exactly on the cut-off, and the stated reason does not mention the mix-up.

**Novel:** In Search of the Castaways  
**Character:** Jacques Paganel

> Paganel had planned for months to sail to Patagonia, and he boarded the Duncan on purpose after studying Lord Glenarvan’s route.

**Step 1. Split into claims**

1. Paganel had planned for months to sail to Patagonia, and he boarded the Duncan on purpose after studying Lord Glenarvan’s route.

**Step 2. Retrieve passages about Jacques Paganel**

- **[1]** chapter 7: "Well," said Glenarvan, "he can do so now, if he pleases, at our first landing. At this moment Paganel, woeful and humble, reappeared on deck, after convincing himself that his baggage was on board. He kept repeating those fatal words: "The Duncan! the Duncan! He could find no others in his vocabulary.
- **[2]** chapter 7: Now, since this is a pleasure voyage----" The negative reception that met Paganel's proposal did not permit him to develop it. He paused. "Monsieur Paganel," said Lady Helena at length, "if this were only a pleasure voyage, I would answer: 'Let us all go to India,' and Lord Glenarvan would not disapprove. But the Duncan is going to recover some shipwrecked sailors, abandoned on the coast of Patagonia; and she cannot change so humane a course.
- **[3]** chapter 9: He was particularly interested in this young girl; and this feeling he concealed so well, that, except Miss Grant and himself, no one on board the Duncan had perceived it. As for the learned geographer, he was probably the happiest man in the southern hemisphere. He passed his time in studying the maps with which he covered the cabin-table; and then followed daily discussions with Mr Olbinett, so that he could scarcely set the table. But Paganel had all the passengers on his side except the major, who was very indifferent to geographical questions, especially at dinner-time.
- **[4]** chapter 9: In the meantime the Duncan was proceeding at a remarkable rate. She cut the Tropic of Capricorn, and her prow was headed toward the strait of the celebrated geographer. Now and then the low shores of Patagonia were seen, but like an almost invisible line on the horizon. They sailed along the coast for more than ten miles, but Paganel's famous telescope gave him only a vague idea of these American shores.
- **[5]** chapter 10: In the former, after ascertaining his situation, we will join the Duncan on the eastern coast, sail to Buenos Ayres, and with a detachment, organized by the major, can overcome all the Indians of the Argentine Plains. "Yes, yes, your lordship," answered Captain Mangles; "and I will add that this passage of the continent will be without peril. "Without peril, or fatigue," continued Paganel. "How many have already accomplished it who had scarcely our means for success, and whose courage was not sustained by the grandeur of the undertaking!
- **[6]** chapter 10: "And he will help us, madam," answered Jacques Paganel; "for, I assure you, we shall help ourselves. "Forward!" shouted Captain Mangles to his engineer. "_En route_!" returned Glenarvan; and at the same instant that the travelers, giving reins to their animals, followed the road along the shore, the Duncan started again at full speed on the highway of the ocean.
- **[7]** chapter 27: Glenarvan explained that the shipwreck had not taken place on the shores either of the Pacific or the Atlantic, and that, consequently, the document had been wrongly interpreted so far as Patagonia was concerned; that Paganel, by a sudden inspiration, had discovered the mistake and proved that they had been following a false trail. The geographer was accordingly asked to explain the French document, which he did to the satisfaction of every one. When he had finished his demonstration, Glenarvan announced that the Duncan would immediately set sail for Australia. The major, however, before the order was given, asked permission to make a single remark.
- **[8]** chapter 56: He accordingly proposed to Glenarvan to sail for Talcahuana Bay, where the Duncan had already procured supplies before undertaking her voyage. This was a direct passage. Then the yacht, with ample provisions, could double Cape Horn, and reach Scotland by way of the Atlantic. This plan being adopted, the engineer was ordered to force on steam.

**Step 3. The LLM judges the backstory against those passages**

Raw P(contradicts): 0.000518. Calibrated: **0.504** (0.5 or more means contradicts)

**Verdict: CONTRADICTS**

**Step 4. The LLM's stated reason** (written after the verdict; may itself be wrong)

> The backstory contradicts the novel because Paganel is depicted as a passenger who was "woeful and humble" after losing his baggage [1], rather than someone who planned to sail to Patagonia. Furthermore, the novel establishes that he was a passenger on a voyage to recover shipwrecked sailors [2], and his interest in the route was part of his role as a geographer on board [3, 4].

## 4. A labelled case the model gets wrong

Labelled **contradict** by the organisers. The passages found say nothing about his youth, and the checker treats silence as consistent.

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
- **[4]** chapter 49: The mission established at Pukawa, on the western shores, no longer existed. The missionary had been driven by the war far from the principal dwellings of the insurrectionists. The prisoners were helpless, abandoned to the mercy of the vengeful Maoris, and in that wild part of the island to which Christianity has never penetrated. Kai-Koumou, leaving the waters of the Waikato, passed through the little creek which served as an outlet to the river, doubled a sharp promontory, and landed on the eastern border of the lake, at the base of the first slopes of Mount Manga.
- **[5]** chapter 49: "Listen," continued Kai-Koumou. "Tohonga, the high-priest of Nouï-Atoua, has fallen into the hands of your brothers. He is prisoner of the Pakekas (Europeans). Our god commands us to ransom his life.
- **[6]** chapter 50: No native was seen; only the sentinels guarded in turn at the door of their prison. But on the third day the huts were opened. The savages, men, women, and children, to the number of several hundreds, assembled in the pah, silent and calm. Kai-Koumou came out of his house, and, surrounded by the principal warriors of his tribe, took his place on a mound several feet high in the centre of the fortification.
- **[7]** chapter 52: Glenarvan, likewise, recognized the sepulchre of the Maori chief. In their wanderings they had come to the top of the Maunganamu, where Kara-Tété had been buried. Followed by his companions, he climbed the sides of the peak, to the very foot of the tomb. A large opening, covered with mats, formed the entrance.
- **[8]** chapter 53: But if Kai-Koumou was outwitted, they believed themselves safe from all the savages of New Zealand. A whole day must pass before the decisive attempt could be made, and they employed their time in arranging a plan of escape. Paganel had preserved his map of New Zealand, and could therefore search out the safest routes. After some discussion, the fugitives resolved to proceed eastward towards the Bay of Plenty.

**Step 3. The LLM judges the backstory against those passages**

Raw P(contradicts): 1.63e-05. Calibrated: **0.392** (0.5 or more means contradicts)

**Verdict: CONSISTENT**

**Step 4. The LLM's stated reason** (written after the verdict; may itself be wrong)

> The provided passages do not mention Kai-Koumou's age, his past, or any interactions with convicts or individuals named Ayrton. Therefore, the backstory does not contradict the novel's established facts.
