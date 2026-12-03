# Ecliptix — Same Number Twice
## Chapter Two: Same Number Twice

Tsai Yu-Ching read the email at seven fifty in the morning, standing up, with her coat still on.

She had not meant to. The security inbox rotated between the four engineers who ran the Hsinchu facility, a week at a time, and this was her week, and on her weeks she checked it on her phone while the kettle boiled, because almost everything that arrived there was a vendor trying to sell them something or a student who had found a typo in the log's documentation and wanted credit for it. Nobody wrote to security@ about anything real. That was what the facility was for: being a place where nothing real happened, very carefully.

This one was encrypted, which was unusual. She took it to her desk on the second floor, decrypted it on the machine that held the inbox key, and read it standing, coat on, bag over her shoulder.

Then she sat down.

The sender was a refurbisher in Rotterdam. Tsai had never heard of her. The email was plain and short and had clearly been written by someone who expected not to be believed and had decided to make that difficult. Six serial numbers. Three raw certificate chains attached. The name of an intermediate that, the sender said, did not appear in the log. Three log mirrors checked. *I have not shared this with anyone else.*

Tsai downloaded the chains and checked them on her own tools, which took four minutes. The device certificates were signed by the intermediate. The intermediate was signed by the Root.

She searched the log for the intermediate. Nothing.

She sat with her hands on the desk for a while. Outside the window the morning traffic was coming into the science park, scooters filing between the cars. Somewhere down the corridor someone laughed at something on a phone.

The Root had signed twenty-three certificates in its life. Tsai could have named most of them. She had been in the room for nineteen.

---

The cellar was three floors underground and had no name on the drawings except B3-07, which was how the building's maintenance contractors knew it, as a room they were not allowed into. Everyone who was allowed into it called it the cellar.

Tsai went down at nine, for her weekly check, which was not due until Thursday. She signed the access log at the first door, badged through the second, and stood in the airlock while the camera above her compared her face with the face it had on file. The third door opened. The lights came on in banks, one and then the next, over a room the size of a large classroom with nothing in it but a steel table, seven chairs, a camera rig on a tripod, and against the far wall, two safes.

She did not open the safes. Opening them took four Crypto Officers out of seven, each with their own key and code, and the officers lived in seven different countries. She was the only one who lived in Taiwan. On an ordinary weekday she could no more open the safes than she could fly.

What she could do was look. Each safe had a narrow window of armoured glass. Inside the left safe, on a shelf, sat the hardware security module that held the Root: a grey box the size of a hardback book, sealed in a clear tamper-evident bag with a long serial number printed on its seal. Inside the right, the backup, in its own bag. She read the bag numbers through the glass and compared them with the binder on the table, and with the numbers recorded on video at the end of the last ceremony, five months ago. They matched. She photographed both seals. She looked for the silvery whitening that would show if anyone had stretched the plastic. There was none.

The module would not sign anything unless four officers inserted their own smartcards. The smartcards were not here. Hers was in a safe-deposit box at a bank on Guangfu Road, in its own numbered bag. The other six were in Tokyo, Santiago, Nairobi, Montreal, Frankfurt and Pune.

Everything was where it should be. Everything was sealed. Nothing had been used.

And six boards in a cage in Rotterdam carried a signature that could only have come from inside that grey box.

She called Hiroshi Mori from the car park, because the cellar had no signal by design and the second floor had too many people. It was ten in Tokyo. Mori was sixty-three, had been an officer since the Root was made, and chaired the Consortium's security committee the way he did everything, slowly and without ever raising his voice.

"Read me the intermediate's name," he said.

She read it.

"That isn't ours."

"No."

"And the chain is good."

"I checked it twice. The Rotterdam woman checked it three times. It's good."

There was a long silence on the line. She could hear a train somewhere behind him, the chime of a door.

"The seals?"

"Intact. I was down this morning. Both bags match the last ceremony."

"Then someone used it inside a ceremony and didn't log it," Mori said. "Which means four of us." He said it the way he would have read out a line in the script. "Four of us in the room, and the camera, and the auditor, and the witnesses. All agreeing to sign something and leave it out."

"Yes."

"Do you believe that?"

Tsai looked across the car park at the science park's grid of identical buildings, their glass catching the sun.

"I don't know," she said. "I've been trying to decide which four."

"So have I," Mori said. "Since you started speaking." Another pause. "I don't like the people I'm imagining. Let's not imagine them yet. Do the audit first. All of it. Every time it has ever signed anything."

"I know."

"I'll convene the committee. Don't tell anyone else."

"There isn't anyone else," Tsai said, and he made a small sound that might have been agreement and hung up.

---

She did the audit on paper, in the afternoon, at the table in the second-floor meeting room with the blinds down, because she had learned long ago that she thought more slowly with a pen and that slowness was useful.

Twenty-three certificates. She wrote them in a column: the date of each ceremony, the name of each intermediate, the officers present. She pulled each from the log and checked its signature against the Root's public key, which hung in a frame in the facility lobby, and also, she remembered for no reason, on the wall above the Rotterdam woman's test bench, if the woman's email was anything to go by. Twenty-three valid signatures. Twenty-three log entries. Thirty ceremonies' worth of videos, all public, all archived, which nobody had ever watched except students and a few odd people on the internet who collected them.

She made another column for the signatures that were not certificates.

Every ceremony began the same way. Before the module signed anything that mattered, it signed a test record: a short, meaningless string printed in the script, so that the officers and the auditor could see on the screen that the module was awake and its signature verified. The test signature appeared on the monitor. Someone read the first and last eight characters aloud. The auditor ticked a box. Then the test record was discarded, because it was not a certificate and had no business in the log. It existed for a minute on a screen, and in a video, and then nowhere.

She sat back.

If the module and its backup had never left their bags, and the key had been used outside them, then the key existed outside them. The module was built so that the key could not be copied out. She believed that; she had read the evaluations, the certification reports, the pages of tests. So the key had not been copied.

Which left one way to have it without having the box.

Tsai had been a cryptographic engineer for twenty-two years. She knew the failure everyone in her trade knew, the one they warned students about in their first month. The Root signed with an elliptic-curve scheme that had been standard when it was made. Every signature in that scheme was built from three things: the private key, the message, and a secret random number, freshly drawn, used once and thrown away. The finished signature was two numbers, and the first of them came straight from that one-time number. If the number was ever used twice, for two different messages, then anyone holding both signatures had two equations with the same two unknowns in them: the one-time number, and the private key. Two equations, two unknowns. A schoolchild could solve it with patience. A laptop could solve it before you'd finished blinking. It had happened before, to a games company, years ago: a signing key meant to protect a console from the whole world, recovered by people who noticed that the company's signatures all began with the same first number.

Modern implementations made this impossible by deriving the one-time number from the key and the message, so it could never repeat by accident. The Root's module was not modern. It had been bought twelve years ago from a firm called Kestrel Secure Systems, model KS-7, and it drew its one-time numbers from a random generator.

She remembered, as if someone had opened a drawer in her head, an advisory. Kestrel, eight or nine years ago, a short notice in the dry language vendors use when they want to admit something without saying it. *Under certain conditions of unclean power loss, the KS-7 may resume its random bit generator from a state preserved in non-volatile memory, to reduce restart latency.* The committee had discussed it. They had concluded, correctly, that it did not matter, because the Root's modules ran on two uninterruptible supplies in a room three floors underground, and never lost power.

Except once.

Tsai put the pen down.

---

It had been her first ceremony.

She had been thirty-four, newly appointed, the youngest officer by fifteen years, the only one who lived in Taiwan, nervous enough that she had memorised the entire script, including the parts that were other people's lines. It was the fourth ceremony in the Root's life. They were to sign a new intermediate for one of the large fabs. Six officers present. Two witnesses from the Consortium's members. An auditor from a firm in Zürich.

The test signature had gone up on the screen and verified, and Mori had read the first and last eight characters, and the auditor had ticked her box. Then the lights had gone out.

She remembered the dark more clearly than anything else about the day: the total underground dark, a second and a half of it before the emergency lighting came up red. A substation fault somewhere in the science park. The uninterruptible supplies should have carried the room, but the transfer switch on the first had failed and the second had been under maintenance, which was the kind of coincidence the committee spent the next month writing reports about. The module had lost power for forty seconds.

The script had a section for this. Tsai had memorised it. On unclean shutdown, the officer of the day was to restart the module according to the vendor's procedure, run its self-test, and if the self-test passed, continue.

She had been officer of the day. It had been her hands, in the red light, holding the restart button down for five seconds and watching the status lights cycle, and her voice, steadier than she felt, reading out the self-test result. Pass. Mori had nodded at her across the table. They had continued. The next thing the module signed was the real intermediate, and it went in the log, and afterwards in the corridor Ruiz, the officer from Santiago, had put a hand on her shoulder and said, *You will be very good at this*, and she had gone home and slept for ten hours.

---

She watched the video that night, alone, in the meeting room, with the blinds down and the door locked.

The ceremony videos were long and dull, shot from a fixed camera over the officers' shoulders, with a second camera on the screen. She skipped through the opening reading, the unsealing of the bags, the cards going into the reader one by one. She found the test signature forty-one minutes in.

It was on the screen for nine seconds. Two long hexadecimal numbers, one above the other, the first labelled r and the second s. The camera on the screen stood slightly to the left, and the monitor had a glare across its top right corner from a ceiling light, and the video had been compressed for the archive, and the characters were small.

She paused it. She stepped forward frame by frame until the glare was lowest. She copied the first number onto paper, character by character, sixty-four of them. Then she went through the nine seconds again, pausing on a different frame, and copied it again. Two of her characters disagreed. A B that might have been an 8. A D that might have been a 0. She found a frame where the glare had shifted and both were clear. It took her forty minutes to be sure of every character.

Then she pulled up the log entry for the intermediate signed that day, the first thing the module had signed after she pressed the button. She took its signature apart and wrote its first number under the one she had copied from the screen.

She did not need to compare them character by character. She saw it at once, the way you see your own face in a shop window before you realise it's yours. She compared them character by character anyway.

Sixty-four characters. The same.

The test before the dark, and the first real signature after it. Two different messages. One secret number, used twice, because a machine built to restart quickly had restarted from where it left off, and nobody in the room had known it could.

The second numbers were different, as they would be. Two different messages, two different second numbers, one shared first. Two equations. Two unknowns.

---

The facility kept an air-gapped laptop in a locked drawer in the cellar's anteroom, for checking things that should never touch a network. Tsai took it out at a quarter past midnight, signed for it in the binder, and carried it back up to the meeting room.

She typed in the two signatures, the two messages, and the curve's public parameters, which were printed in every textbook. She wrote the arithmetic out the long way, in a few lines, because she wanted to see it and not trust a library she had not read.

It took less than a second.

The screen showed a number. Sixty-four characters. She looked at it with the feeling you have looking down from a height, an awareness of the ground that is almost physical. Then she did the last check, the one that turns a suspicion into a fact. From any private key you can compute its public key, easily, in one direction only. She computed this one.

She did not need to go down to the lobby. She had known the Root's public key by heart for twelve years. She read the screen anyway, all of it, and then went down in the dark, past the sleeping security desk, and stood in front of the frame and read the number printed there, character by character, against the number she had copied onto a scrap of paper in her hand.

The same.

The Root's private key was not in two grey boxes three floors underground. It was in a public log and a public video and arithmetic a schoolchild could do. It had been there for twelve years. Anyone who had watched the fourth ceremony carefully enough, and wondered about the right two numbers, could have it.

Someone had.

---

She wiped the laptop with the facility's erasure tool, and then, because she did not trust the tool tonight, took the drive out, sealed it in an evidence bag, and wrote the bag number in the binder. She burned the scrap of paper in the sink of the second-floor kitchen and ran the tap over the ash. Then she sat on the kitchen floor with her back against the cupboards, which she had not done since she was a student.

At two in the morning she called Tokyo. It was three there. Mori answered on the second ring, as if he had been awake.

"It isn't an insider," she said.

"Tell me."

"It's arithmetic." She told him. It took four minutes. He did not interrupt once. When she finished there was a silence long enough that she checked the screen to see if the call had dropped.

"The fourth ceremony," he said.

"Yes."

"The power cut."

"Yes."

"I read out the test signature. First eight and last eight." His voice did not change at all. "I remember reading it."

"I pressed the button," Tsai said. "Hiroshi. It was me. I restarted it. The procedure said to, and I did it, and it came back up with the same number in it, and we signed the intermediate, and we all went home." She found she was holding the phone very hard. "It was my hands."

"It was the procedure," Mori said. "Which I wrote. And the vendor's design, which we read about years later and decided didn't matter. And the switch that failed, and the backup that was in maintenance. You were thirty-four. You did what we asked." A pause. "That will be true, and it won't help you at all for a long time. I know. I'm telling you anyway."

She didn't answer.

"Yu-Ching," he said. "Go home. Sleep if you can. Don't drive if you can't. I'll call the committee for six your time. We'll need all seven of us." He breathed out slowly, the first sign of anything she had heard from him all day. "And then I suppose we'll need to tell some people who will wish we hadn't."

After he hung up she stayed on the kitchen floor until the window over the sink began to grey, and the first scooters came into the science park, and the building began, floor by floor, to fill with people for whom it was an ordinary Thursday.
