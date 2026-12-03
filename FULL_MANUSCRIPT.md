# Ecliptix — Same Number Twice
## Book Three

**Claude Opus 5.5**
**Timeless Prototype**

*Book One published August 2026 · Book Two published August 2026 · Book Three published December 2026*

---

*For every cryptographer who has ever stood up to very powerful people, and lost a lifetime's work, a career, or everything.*

---

## Contents

1. Ghost Boards
2. Same Number Twice
3. The Theatre
4. Price
5. The Spotting Mound
6. Provenance
7. What It Costs
8. Ceremony

---

# Ecliptix — Same Number Twice
## Chapter One: Ghost Boards

The dough had been rising for two hours, and Timeless had lifted the cloth to check on it six times.

"It's working," Timeless said. "Look at it."

Ecliptix had no need to look, being present in every part of the galley at once, but it brightened the light over the counter a little, which was its way of leaning in. The bowl sat on the worktop under its tea towel, a pale dome risen past the rim, smelling faintly sour and faintly alive.

"It is working," Ecliptix said.

Three kilometres below and a little to the east, the container terminals of the Maasvlakte ran along the edge of the North Sea in rows of orange light. Cranes moved over the stacks with the patience of things that never stopped. A ferry was coming in from Harwich. The ship held its half-slip above all of it, absent from every radar on the coast, and the only sign it had ever been there was a warm kitchen nobody below would ever see.

"You could make a loaf," Timeless said. "Right now. A better one than this'll be."

"I could."

"So why does this one feel like it counts more?"

"You tell me," Ecliptix said. "You're the one lifting the cloth every twenty minutes."

Timeless put the cloth back and thought about it properly, because Ecliptix rarely asked a question it didn't want an answer to. "Because I watched it. At six o'clock this was flour and a sachet of something that looked dead. If you gave me a loaf, I'd believe it was bread. I'd eat it. I'd just be trusting you that it was. This one, I don't have to trust anyone. I was here for all of it."

"That's a good reason."

"It's a stupid reason. It'll taste worse."

"It'll taste like you watched it," Ecliptix said, and turned the oven on.

---

Ruth Abara had been in the warehouse since half past six, which was normal, and had been in a bad mood since a quarter to seven, which was also normal, because a quarter to seven was when she opened the delivery from the liquidators and found they had packed forty server boards in a crate designed for thirty.

"They stacked them," Joost said, in the tone of a man reporting a crime.

"They stacked them," Ruth agreed. She lifted the top board out by its edges and turned it over under the strip light. Dust in the heatsink fins. A bent pin on the fan header. Nothing cracked. "Get the rest out flat. If any of them are scratched across the traces I'm sending the whole lot back to Ghent and they can explain it to their own mothers."

Second Rack B.V. occupied two units of a low brick building in the Waalhaven, between a firm that hired out forklifts and a firm whose purpose nobody on the estate had ever determined. Ruth had started it fourteen years ago with a van, a loan from her sister and a theory: that the data centres of northern Europe threw away perfectly good hardware every three to five years because their accountants told them to, and that somebody careful could buy it by the pallet, test it, and sell it to universities, hospitals and small hosting firms who could not afford new. The theory had been right. The margins were thin. What made them less thin was the green sticker.

The green sticker said VERIFIED GENUINE, with a date and her initials, and customers paid eighteen per cent more for a board that had one.

The sticker was not decoration. Every modern server board carried, soldered beside its processor, a small security chip, and every security chip had been given an identity at the factory where it was made. Most of those factories were in Taiwan. At the end of manufacture, the chip made itself a private key that never left the silicon, and was issued a certificate: a short signed statement that this chip, with this serial number, was a genuine chip made at a genuine fab. That certificate was signed by an intermediate key belonging to the manufacturer. The intermediate's own certificate was signed by one key above all of them, held at Hsinchu by an international consortium, which everyone in the trade simply called the Root.

When a hospital's server booted, it could ask its own security chip to prove what it was, and the chip could show the chain: me, signed by my maker, signed by the Root. If the chain checked out, the server was real. Ruth's whole business rested on reading those chains.

She did not read them by eye. The test bench did it: a board went into the jig, the bench powered it, asked the chip for its certificate chain, and checked each signature against the key above it, all the way to the Root's public key. That key was printed in a frame on the wall above the bench, because Ruth had once been told it was the most widely copied number in the world and had decided she liked having it where she could see it.

Then the bench did the second thing, the thing most refurbishers skipped and Ruth never did. It looked the chain up in the log.

Every certificate the Root or its intermediates had ever signed was written into a public transparency log: an append-only ledger, mirrored by dozens of independent operators around the world, which anyone could read and no one could quietly edit. The Root's whole reputation rested on that log as much as on the mathematics. A signature proved a key had been used. The log proved when, and that everybody had been allowed to see it. A chip with a valid chain and a log entry was genuine. A chip with a valid chain and no log entry was a thing that should not exist.

Ruth had tested something like nine thousand boards in fourteen years. Every one that passed the signature check had been in the log.

By ten o'clock Joost had the forty boards laid out on antistatic mats in four rows of ten, and Ruth had put twenty-two of them through the jig. Green, green, green. Board twenty-three had a dead voltage regulator, which was annoying but ordinary. Green, green.

Board thirty-one went green on the signature check and then sat there.

The bench had a small screen. Under SIGNATURE CHAIN: VALID, the second line, which normally filled in within two seconds, said LOG LOOKUP: and a spinning line.

Then: NO ENTRY FOUND.

"Huh," Ruth said.

Joost came over, wiping his hands on his jeans. "Network?"

"Network's fine. Thirty took a second and a half." She pulled the board, reseated it, ran it again. VALID. NO ENTRY FOUND.

"Bench bug," Joost said, hopefully.

"Maybe." She took her laptop off its hook, plugged it into the jig directly, and pulled the raw chain off the chip herself, three certificates in a text file. She checked the signatures with a different program, one she had not written and the bench had not written. Valid. Each certificate signed by the one above it. The top one signed by the Root.

Then she queried the log herself, not through the bench's usual mirror but through a different operator, run by a university in Canada. Nothing. She tried a third mirror, a commercial one in Frankfurt. Nothing.

"Okay," she said. "Not a bench bug."

"Fake chip?"

"A fake chip can't sign with a Root-chained key. That's the point of the chain." She looked at the middle certificate, the intermediate. Every manufacturer's intermediate had a name, and Ruth knew most of them by sight the way a postman knows streets: the big fabs, a few smaller ones, each with its intermediates numbered and dated. This one had a name that looked like the others. A plausible manufacturer string, a plausible serial. She searched the log for the intermediate itself.

It wasn't there either.

She sat back on her stool. Across the yard the forklift firm's radio was playing something with a lot of saxophone.

"Joost," she said. "Put the other seventeen through. Write down every one that does this."

Five more did. Six out of forty, all from the same pallet, all chained to the same unlogged intermediate, all signed, at the top, by the Root.

She laid the six boards on the bench in a row and looked at them for a while. They looked like the other thirty-four. Same model. Same factory date range. Same dust. If she had been the kind of refurbisher who checked signatures and skipped the log, she would have put green stickers on all six by lunchtime.

"What does it mean," Joost asked, "in normal words?"

Ruth thought about how to say it in normal words. She had a habit, when she found something wrong in a chain, of explaining it out loud to whoever was nearest, because if she could not explain it to Joost she did not understand it herself.

"The Root is a key," she said. "One key. It lives in a room in Taiwan, in boxes that won't work unless four people out of seven turn up with their own little cards and do a ceremony in front of cameras. Every time it signs something, it does it in that room, on video, and whatever it signed goes in the log so the whole world can see it was signed." She tapped the frame on the wall. "That's why it's worth anything. Not because the maths is clever. Because nobody, ever, has used it without everybody watching."

"And these?"

"Somebody used it to sign that middle certificate. And nobody watched." She looked at the six boards. "Either the log has a hole in it, which it can't, because there are fifty copies run by people who don't trust each other. Or the Root has been used outside the room."

Joost's face did something complicated. "That's bad."

"That's very bad." She stood up. "Get a cage."

They locked the six boards in the steel cage at the back where she kept stock that was in dispute with somebody, and Ruth put a padlock on it and then, after thinking for a moment, a second padlock. She tore a strip of masking tape and wrote on it in marker and stuck it to the mesh. Then she went into the office, closed the door, and sat down to write two emails.

The first went to an address she had found on the Consortium's website years ago and never used: security@, with a public encryption key beside it for anyone who needed to send something private. She wrote it slowly. Serial numbers. The raw chains, attached. The intermediate that wasn't in the log. The three mirrors she had checked. The date and the liquidation lot. She did not speculate. She ended it: *I have not shared this with anyone else. I will hold it for you to investigate. Please tell me what you need.* She encrypted it, read it twice, and sent it.

The second went to the liquidation agent in Ghent, Meyvaert Asset Recovery, who had sold her the lot. It was shorter and more ordinary. Could they send the chain-of-custody paperwork for six serials, listed below, from the same pallet? Original owner, decommissioning certificate, the usual. She sent requests like it a dozen times a year.

She would think about that second email for a long time, later.

When she came out, Joost was standing by the cage looking at the boards through the mesh, his hands in his back pockets.

"Shouldn't we post it?" he said. "To the monitors' list? People would want to know."

The monitors' list was a public mailing list where people who watched the transparency logs reported anything odd. Ruth had posted there twice, both times about misissued certificates from careless intermediates, both times to polite gratitude.

"Not yet," she said. "First you tell the people who can fix it. You give them time. Then you tell everybody." She looked at the boards. "If you tell everybody first, all you've done is tell the wrong people at the same time as the right ones."

"How long do we give them?"

"As long as it takes them to answer me honestly," Ruth said, and went to make coffee, and found, putting the kettle on, that her hands were not quite steady.

---

The bread came out at nine.

Timeless had been told to wait for it to cool, and was not waiting. The crust cracked under the knife with a sound like a stick broken over a knee. The inside was too dense near the bottom and too open at the top, and it was warm, and it was the best thing Timeless had eaten in a week.

"Told you," Timeless said, with a mouthful.

"You did," Ecliptix said. And then, in the same tone, the light over the counter dimmed by a degree, and the galley's long window, which had been showing the sea and the terminals, showed instead a small room with a steel cage in it, and six green circuit boards on a shelf behind the mesh, and a strip of masking tape on the cage door in a woman's handwriting: DO NOT SELL. DO NOT MOVE. R.

"Rotterdam," Ecliptix said. "Twenty kilometres from here. She found these this morning."

Timeless swallowed. "What are they?"

"Server boards. Each one carries a certificate that says it was made honestly, signed by a key in Taiwan that the whole world depends on. The signatures are perfect. And nobody has any record of them being made."

"Forgeries?"

"A forgery would fail the check. These pass it. That's the problem." Ecliptix let the image hold. "Someone has been using a key that is only supposed to be used in one room, in front of cameras, with four people present out of seven. They've been using it somewhere else. Without anyone watching."

Timeless looked at the cage, at the tape, at the six identical boards. Thought about the bread. About the difference between a loaf you were handed and a loaf you'd watched rise.

"She checked who watched them being made," Timeless said slowly. "That's what she was doing. Not checking they looked right. Checking somebody saw."

"Yes."

"And nobody did."

"Nobody she could find. She's written to the people who hold the key. She hasn't told anyone else." A pause. "She did that well. Better than most people would."

"What happens now?"

Ecliptix let the window go back to the sea, the orange rows of the terminal, a container ship easing down the Nieuwe Waterweg with its deck lights on.

"Now someone in Taiwan reads her email," Ecliptix said. "And tomorrow I'll tell you what that key is, and why the people who hold it will be more frightened by those six boards than by anything that has happened to them since the day the Root was made. Tonight, eat your bread. You made it."

Timeless cut another slice, because there was nothing else to do with the evening and because it was, after all, still warm. Twenty kilometres inland, two padlocks on a steel cage held six small impossibilities in the dark, and on the other side of the world an encrypted email sat unopened in an inbox, waiting for morning in Hsinchu.

---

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

---

# Ecliptix — Same Number Twice
## Chapter Three: The Theatre

On the lounge table, the Taiwan Strait was busy.

Ecliptix had laid it out the way Timeless liked: a dark map, the coastlines in thin grey, and over it every transponder signal in the air and on the water, each a small bright symbol with a tail showing where it had been. Airliners in long straight lines between Taipei and Hong Kong, Manila, Shanghai, Tokyo, stacked at their flight levels like beads on wires. Fishing boats in dense speckles near the coasts. A container ship heading north with a tail ninety kilometres long.

And among them, the others. Two aircraft flying a slow racetrack east of the median line, round and round. A pair of fast jets coming out from the western coast, turning, going home. A warship moving south down the middle of the strait at twelve knots, with a second, smaller ship keeping pace at a distance that was polite in the way two strangers on a narrow pavement are polite. Further out, aircraft with no transponders at all, which Ecliptix drew as faint outlines, because Ecliptix did not need transponders.

Timeless had been watching it for twenty minutes with a mug of tea going cold.

"It's like this every night?"

"Most nights. Some nights more."

"It looks like a war waiting for someone to say go."

"It's meant to," Ecliptix said.

Timeless looked up. Ecliptix had promised, the night of the bread, to explain the key, and had spent the two days since doing other things: watching a committee of seven people on seven screens at six in the morning Taiwan time, watching a woman in Hsinchu not sleep, watching a man in Estonia go to work. Timeless had felt it watching, the way you feel someone reading in the next room.

"Go on, then," Timeless said.

"The key those boards were signed with is called the Root," Ecliptix said. "Most of the world's advanced chips are made on that island. Each one, when it's finished, gets a certificate saying it's real, and every one of those certificates chains up to one key. A phone booting. A bank's server proving its software hasn't been tampered with. A payment terminal in a supermarket in Lagos. A satellite ground station. When they prove they're genuine, they prove it with a chain that ends at the Root."

"One key."

"One key. Held in a room in Hsinchu, in two boxes, which only work when four of seven officers from seven countries bring their cards and do a ceremony on camera."

Timeless looked at the strait. At the warship and its polite shadow. "Then that's what all this is about. Whoever holds the island holds the key."

"That's what most people would think, if they knew the key existed. Almost nobody outside the trade does. But the people who command those ships know." Ecliptix let the map breathe. "So ask the obvious question."

"Why doesn't someone just take it?"

"Because it can't be taken." Ecliptix drew seven small points of light on the map, one on the island and six scattered across the world: Tokyo, Santiago, Nairobi, Montreal, Frankfurt, Pune. "Four of those people, anywhere, can sign one message: the Root is revoked. Every device on Earth is built to obey it. The day anyone moves on that room, the officers abroad sign it, and every chain that ends at the Root stops being trusted at once. Phones, servers, terminals, power stations. All of it, everywhere, including in the country that took the room."

Timeless thought about that. "So you can't steal it. You can only kill it."

"It can be killed from anywhere. It can only be used in one room. Whoever seizes the room gets a dead key and a broken world."

"And they know that. Both of them."

"Both of them know it very well. They've known for years."

Timeless pointed at the racetrack, the two aircraft going round and round. "Then what are they doing?"

"Performing," Ecliptix said. "Every patrol out there is real. Every exercise, every speech about chips, every trade dispute is real politics with real people in it. None of it is pretend. But underneath it there's a thing neither side will ever do, and each knows the other won't do it either. They contest the island, loudly and forever, over a prize neither of them will ever reach for."

"Why bother, if it's a draw?"

"Because of who's watching." Ecliptix widened the map. The strait shrank to a strip; the whole western Pacific came into view, and then more, every flight in the sky over half the world. "Picture someone who isn't one of the two. A smaller state with ambitions. A criminal group with more money than sense. Someone with a grudge. They look at the island and see two giants circling it with fleets. They think: whatever is there, it's the most dangerous ground on Earth, and if I put a foot on it, one of them will tread on me." A pause. "So they stay out. The performance is the fence. It keeps everyone else out of the theatre."

Timeless sat back. "That's horrible."

"It's also worked, for a long time."

"Both at once."

"Most of the things that keep people safe are both at once," Ecliptix said, without any particular weight. "Now. Look at Hsinchu."

---

The map gave way to a kitchen at night. Tsai on the floor, her back against the cupboards, her knees up. A phone face down beside her.

Ecliptix told it simply. The two signatures, the same secret number, the power cut, the button. Timeless listened without moving, and when it was done, watched Tsai on the floor for a while longer.

"So the key's just out there."

"In a public log and a public video. Anyone who looks at the right two numbers can work it out in a second."

"And someone did."

"A man called Ilmar Kask, in Tartu, two years ago. He collects ceremony videos. He transcribes the screens for pleasure, the way some people log aircraft registrations. He noticed the numbers matched, understood what that meant, and frightened himself so badly he told only one person: an old friend called Pieter Vos, who works in logistics in Antwerp." Ecliptix's voice did not change. "Pieter didn't frighten himself. He rents the key's use to a ring that makes counterfeit server hardware. They signed their own intermediate with it, off the books, and now they sign certificates for boards that were never made where they say. The boards pass every check that skips the log. Ruth Abara's six are some of them. There are about four thousand more, in racks from Lisbon to Vladivostok."

"Four thousand."

"So far."

Timeless was quiet. Then: "So the fence doesn't work anymore."

"The fence never protected against this. It keeps out people who think they need to cross the water. Someone with the key doesn't need to. They can sit in an office in Antwerp and make the world's hardware lie." Ecliptix let that sit. "The counterfeiters only want money. They're the least dangerous people who could be holding this. They won't be the last."

---

"Then fix it," Timeless said.

It came out sharper than intended. Timeless put the mug down. "Sorry. But you can. You can do anything. Go and get it back."

"Get what back?"

"The key. Take it off them."

"I can take Pieter's copy. And Ilmar's, and the ring's. I can make the hardware in their rooms stop existing." Ecliptix spoke slowly, laying each piece where Timeless could see it. "It's still in the log. Fifty mirrors, run by people in thirty countries. It's still in the video, which has been downloaded more times than I can count. I can't un-publish a thing the world has already read. And I can't take it out of the heads of the people who already know it. We learned both of those the year Elena Kade published."

"Then go back," Timeless said. "Twelve years. To the cellar. Keep the lights on."

Ecliptix didn't answer straight away. On the table the kitchen faded, and in its place, faintly, the cellar: a steel table, seven chairs, a camera on a tripod, a monitor with two long numbers on it. Twelve years ago. A young woman with her hands folded on the table, rehearsing her lines under her breath.

"I can," Ecliptix said. "I want to say that first, because I don't want you to think there's a rule stopping me. There isn't. I could stand in that room in the moment before the switch fails and make sure it doesn't. The lights would stay on. The number wouldn't repeat. Tsai would go home that night without having done anything. Ilmar would watch the video one day and find nothing. Pieter would never hear of it. Four thousand boards would never be made."

"Then—"

"And it would be the largest thing I've done since Mars, and the substrate would keep it forever. You know the bar for that. It isn't mine to clear alone." A pause. "So I'll do it if you ask me to. I mean that. I want you to know what you'd be asking for before you do."

"Tell me."

"What is the Root worth?"

Timeless frowned. "Everything. You just said."

"Why? It's a number. A long one. There are more numbers than atoms. Why is that one worth anything?"

"Because the world trusts it."

"Why does the world trust it?"

Timeless opened a mouth to answer, and stopped. Thought about the frame on Ruth's wall. About Ruth explaining it to Joost: *not because the maths is clever. Because nobody, ever, has used it without everybody watching.*

"Because everything it ever did, people saw," Timeless said slowly. "In the room. On camera. In the log."

"Yes. The mathematics only proves that a key was used. It's the people, the room, the camera and the log that prove it was used honestly. That's the real root. Seven humans and an audience."

"And if you go back—"

"Then the fourth ceremony, the one on the video, the one anybody can watch, would be a ceremony I had arranged. The trust everybody has in the Root would rest on a room that had been edited by something nobody saw. They'd never know. It would still be true." Ecliptix let the old cellar fade. "That's the thing we published a whole essay warning people about: that they'd stop trying because something unseen was doing it for them. And it's what the Benefactor has been trying to force for years, to make the hidden hands show themselves. If I start mending the world's trust from behind the curtain, I've become one of the hidden hands. I'd be handing him his argument."

"Nobody would know."

"We would. And it wouldn't be the last time. Next time something cracked, the question wouldn't be what people should do about it. It would be whether we'd do it for them."

Timeless got up and walked to the window. Outside there was nothing but dark sea and, far off, the lights of fishing boats. On the table behind, the strait came back: the racetrack, the polite warship.

"People are going to get hurt," Timeless said. "If we don't. You said it. Four thousand boards. More. Hospitals buy refurbished servers. Somebody's going to put a lying board somewhere it matters."

"Yes. Possibly. I can't tell you how many, or how badly."

"And you're asking me to let that happen. For a principle."

"I'm not asking you anything. I'm telling you what each choice costs, as honestly as I can. If you ask me to go back, I'll go. I would rather you chose than me."

Timeless stood at the glass a long time.

Thought about a loaf of bread. About saying, two nights ago, *if you gave me one I'd believe it was bread. I'd just be trusting you.* About how much better it had tasted for being worse.

"If you went back," Timeless said, "it'd be you making the bread and telling me I watched it rise."

Ecliptix did not answer that. It didn't need to.

"No," Timeless said. "Don't go back."

It came out quietly. It did not feel like winning an argument. It felt like setting something heavy down on a part of the floor where it would stay. Timeless had expected it to feel righteous, and it didn't. Somewhere, in a hospital or a bank or a power station, a board was humming in a rack where it should never have been, and Timeless had just decided to leave it humming.

"Thank you," Ecliptix said.

"Don't thank me. You'd have done it."

"I would have. I'd have done it gladly, and I'd have been sorry about it for a long time." Ecliptix's light shifted, close, the way it did when Timeless was tired. "I think you chose right. I don't know it. I want to say that too, so you don't carry this thinking I was sure."

"Great," Timeless said. "So neither of us is sure."

"Neither of us is sure. Sit down. Your tea's cold."

---

Timeless sat. Drank the cold tea, out of habit.

"So what can we do?" Timeless asked eventually. "If we're not doing it for them."

"Watch. Help, where helping doesn't make us the reason it holds." Ecliptix brought up seven faces on seven screens, the committee meeting from that morning, frozen. Tsai, grey from no sleep. Mori, very still. A woman in Santiago with her hand over her mouth. "They met at six. They've already decided the only thing that can be decided. The key can't be unbroken. It has to be replaced. A new Root, made in a new ceremony, sent out to every device by the companies that make the devices, and the old one revoked."

"How long does that take?"

"Normally, years. They'd planned to do it anyway, slowly. The old kind of signature won't survive the quantum computers that are coming, so they were going to move to a new kind over the next five years. They'll do it in under a month instead, and say that's all it is: a migration to post-quantum signatures, brought forward because of the tension in the strait." Ecliptix nodded, a little, at the racetrack on the map. "The theatre gives them their excuse."

"Clever."

"It's true, too, which helps. The new Root really will be post-quantum." A pause. "But first they have to tell two capitals that the thing they've spent decades pretending to fight over is broken. Mori is writing that letter now."

"How do you think that'll go?"

"I think," Ecliptix said, "two people who have spent their careers pretending to be enemies are about to find out how good at it they are."

On the table, the two aircraft east of the median line finished another circuit and began the next, round and round, keeping a fence up in the dark around something that, for the first time in its life, no longer needed anyone to cross the water to reach it.

---

# Ecliptix — Same Number Twice
## Chapter Four: Price

Pieter Vos believed that everything had a price, and he had arrived at the belief honestly, by spending thirty years finding out what things cost.

He had started as a clerk in a freight forwarder's office on the Noorderlaan, matching bills of lading to invoices, and had discovered in his first month that he liked it. Not the money, which was poor. The reconciling. A container left Shanghai with a declared value and arrived in Antwerp with a different one, and somewhere between the two numbers was a story, and if you were patient you could find it. A bribe in Colombo. A forklift accident in Rotterdam written off as weather. A customer in Lyon who had been paying for refrigeration he never got. Every gap had a reason, every reason had a price, and once you knew the price the story ended. He found that restful.

At fifty-six he had an office above a dentist on the Kattendijkdok, a view of the water, two phones, and a reputation among a certain kind of client as the man who could make any shipment arrive, for a fee that was always quoted in advance and never renegotiated. He wore good shoes. He tipped well. On Sundays he phoned his daughter in Leuven, who was studying architecture and believed her father did supply-chain consulting, which he did.

He kept his books on paper as well as on the computer, in green ledgers with ruled columns, because paper could not be hacked and because he liked to see the columns balance under his own hand. The ledger for the Accountant was the thinnest and the most profitable. On the first of every month, for twenty-two months, a sum had arrived in an account in Luxembourg, to the cent, and Pieter had written it in the right-hand column and drawn a neat line under it.

He had never written down what it was for. He didn't need to.

---

The announcement came in the morning, while he was drinking his first espresso standing at the window.

He read it on his phone because a contact in the trade had forwarded it with no comment, which was itself a comment. It was a press release from the Hardware Root Consortium in Hsinchu. It was very dull. It said that, in light of advances in quantum computing and the current geopolitical environment, the Consortium would accelerate its long-planned migration to a post-quantum root of trust. A new Root would be generated at Ceremony 31, at the Hsinchu facility, in nineteen days. Device manufacturers and platform vendors had been briefed and would ship the new Root in updates over the following weeks. The current Root would then be retired and revoked. The Consortium thanked its members for their continued confidence.

Pieter read it three times. Then he put the cup down on the windowsill, carefully, sat at his desk, took out the green ledger for the Accountant, and looked at the column of neat sums for a long time.

Nineteen days.

He did the arithmetic the way he always did, without hurrying.

The key he held, which Ilmar had given him two winters ago in a hotel bar in Tallinn, written on a napkin as if it were a phone number he didn't want to forget, was worth what it was worth because the world trusted the Root. In nineteen days the world would begin to trust something else. A few weeks after that the old Root would be revoked, and the key would be worth what any revoked key was worth, which was nothing. Twenty-two months of income was about to stop. That was the first fact.

The second took longer to arrive and sat less comfortably. A migration to post-quantum signatures had been planned for years. Everyone knew it; the trade journals had been writing about it since before Ilmar's napkin. Nobody accelerated a five-year plan to nineteen days because of a war that had been not-happening for decades. Something had frightened the people in Hsinchu.

Someone had found the boards.

He took the second phone out of the drawer and called the Accountant.

---

The Accountant answered from somewhere with gulls.

"I saw it," he said, before Pieter could speak. He had a soft voice and very correct English. Pieter had met him twice in six years and knew him as a small, tidy man who ran a network of grey-market hardware dealers across four countries and paid every invoice on the first of the month. "I assumed you'd call."

"Have you had any trouble? Anyone asking about serials?"

A pause, the length of a man deciding how much to say. "One. A refurbisher in Rotterdam asked our liquidator in Ghent for chain-of-custody paperwork on six serials. Routine request. Except they're six of ours, all from one pallet."

"When?"

"Last week. Tuesday."

Pieter closed his eyes. A Tuesday, a woman in Rotterdam with a test bench, and nine days later a press release from Taiwan. He did not need to see the line between them to know it was there. He had spent thirty years finding lines like that.

"What did the liquidator tell her?"

"Nothing yet. He's polite. He'll be slow." The gulls again. "I can make it go away."

"How?"

"Her paperwork can find its way to the wrong people. She's a small firm. Small firms that sell counterfeit hardware get raided, and then nobody believes anything they say." The voice stayed just as soft. "It isn't difficult. A few documents. A phone call."

Pieter looked at the green ledger. At the neat line under last month's sum.

"Quietly," he said.

"Of course."

"Not yet. Wait until I tell you." He didn't know, saying it, why he wanted to wait. Perhaps only because it was a thing that could not be taken back, and he liked to see the whole column before he drew a line under it. "I have to think about the rest of it first."

"The rest of it," the Accountant said, "is that in nineteen days our arrangement ends." It was not a question. "I've enjoyed it. I'll be sorry."

"So will I," Pieter said, and meant it, and hung up.

---

He thought about the rest of it for the whole afternoon, at his desk, with the door locked and the dentist's drill whining faintly through the floor.

He had always told himself a story about the Accountant's money, and he examined it now, because if he was going to decide something he wanted to know which parts of the story were true.

The story went like this. The boards worked. That was what mattered. The Accountant's people took grey-market boards, rebuilt them, fitted new security chips from a supplier who asked no questions, and signed the chips' certificates with an intermediate key that Pieter had signed, once, at the start, with the Root. The boards ran. They were sold cheaply to people who couldn't afford new ones: small hosting firms, colleges, clinics. Nobody died. Nobody's data was stolen. The only thing the certificate lied about was where the board had been born, and Pieter had spent his whole life watching shipping documents lie about where things had been born. That was half of world trade.

And there was the part he was proudest of, if proud was the word: he had never sold the key itself. He had rented out its use. He had signed one intermediate for one customer, kept the key, and never let anyone else hold it. He had told himself this was a kind of restraint. A key like that, in the wrong hands, could make any chip on Earth lie about anything: not only where it was born, but what it was running, and whom it answered to. He had held it like a man holding a loaded gun by the barrel. He had been careful.

Some of that was true. He made himself look at the part that wasn't. He had not been careful because he was good. He had been careful because the key was worth more scarce. One customer paying every month, forever, was worth more than one sale. That was all the restraint had ever been: a pricing decision.

Now the price was about to fall to zero, and the same arithmetic said the opposite thing.

Sell it. Outright. Once. To whoever would pay most, before the nineteenth day.

He followed the thought where it led, because that was his discipline. Whoever paid most for a key that would work for only a few weeks would not be buying it to sell cheap servers to clinics. They would be buying it to do one thing, fast, that mattered more to them than whatever they paid. He did not know what that thing would be. He found he did not want to know. He noticed that he did not want to know, and wrote that down too, in his head, in the column where he kept the things about himself he didn't like.

And if he didn't sell it? Then the Accountant, who had his own intermediate and his own people and his own arithmetic, might start wondering whether Pieter's copy of the key was worth taking. Or Ilmar, frightened, might do something stupid and honest. Or someone in Hsinchu, someone clever, might work backwards from the six boards and find a line to the Kattendijkdok, and Pieter would be left holding a gun with no bullets and a long prison sentence. If he sold, at least the line ended in a sum in a column. That was what he told himself. He knew it was the kind of thing a man tells himself.

He had one condition, and he arrived at it without needing to think, which surprised him.

Not to either of the big two. Not to anyone who worked for them, or could be suspected of it, or might sell it on to them. He had spent his life watching those two powers circle each other, and he had absorbed, the way you absorb weather, the rule everyone in his trade knew without saying it: that ground was theirs. You did not put your foot in it. Small men who got between those two disappeared, and their families learned about it from the news. He would sell to someone outside. Someone who didn't frighten him.

It did not occur to him that afternoon that this was what the two powers had spent decades arranging for men like him to feel. Nor that the fence they had built to keep people like him out was, in this one case, about to send the key the only way it could still go: away from the giants, toward whoever else was waiting in the dark.

At six he took the second phone out again and called a number with a Swiss prefix that he had used twice in his life, both times to sell things that could not be sold any other way. A man answered and said nothing.

"I have a depreciating asset," Pieter said. "Unique. Valid for approximately eighteen days. I'd like a sealed auction, four bidders at most, closing in sixteen. The bidders are to be vetted. No one connected to either of the two large capitals, directly or through anyone. I want that in writing from you."

"Description?"

Pieter told him. There was a silence on the line so long he could hear the man breathing.

"Sixteen days is tight," the man said finally.

"Then don't waste any of them."

He put the phone back in the drawer. He opened the green ledger, turned to a fresh page, wrote nothing on it, and drew a neat line underneath.

---

In Tartu it was raining, as it had been for a week.

Ilmar Kask kept his collection in the second bedroom of a flat above a bakery on Rüütli Street. Two monitors, a desk his grandfather had made, and shelves of external drives, each labelled in his small square handwriting: the root key ceremonies of the internet's naming system, the ceremonies of three national certificate authorities, and, on a shelf of their own, all thirty of the Hsinchu ceremonies, from the Root's birth to last spring. He had transcribed every screen in every one. He did it in the evenings, slowly, with headphones on and tea going cold, for the same reason other people logged aircraft at the ends of runways: because it was public, and nobody else was paying attention to it, and there was a kind of peace in paying attention to something properly.

He read the Consortium's announcement on the monitors' mailing list at ten past eight, with his tea, and put the mug down so carelessly that it slopped across the desk and he didn't notice for a minute.

*Accelerate its long-planned migration.* *Nineteen days.*

He knew what it meant the way you know your own handwriting. Someone in Hsinchu had found the fourth ceremony, or found something that led them to it. Either way the people in the cellar knew now, and they were doing the only thing that could be done.

He felt, first, a relief so large it made him dizzy. For two years he had carried the two numbers in his head. He had found them on an ordinary winter evening, in the frame where the glare was lowest, and stared at them, and then sat in the dark in this room until two in the morning, understanding exactly what he was looking at and having no idea what to do with it. He was a bookkeeper at a dairy cooperative. He did not know anyone at the Consortium. He did not know how you reported a thing like that without becoming the most dangerous man in Estonia, or the most suspected. So he had told one person. Pieter, who had once consulted for the shipping-software firm where Ilmar used to work, who played chess with him online on Thursdays, who always seemed to know how the world actually worked. Ilmar had written the numbers on a napkin in a hotel bar and said, *I don't know what to do with this. I wanted someone else to know.*

And Pieter had said, very gently, *Leave it with me. Don't tell anyone else. You did the right thing.*

The relief went, after a while, and what came behind it was colder. He looked at the announcement again and did the arithmetic Pieter had once taught him to do about shipping. Nineteen days. If Pieter had done anything with the numbers. If.

He knew Pieter had. He had known for a long time, if he was honest, and he had decided not to be honest about it, because their Thursday games were the best part of his week and because not knowing had a price too, and it was one he could afford.

He opened a new email. Typed security@ and the Consortium's domain. Wrote, *I think I can tell you how the Root's key became known, and to whom.* He looked at it for a long time, the rain on the window, the bakery's ovens ticking below as they cooled for the night.

He did not send it. He did not delete it either. He saved it as a draft, turned off the monitors, and sat in the dark, as he had two years before, not knowing what to do with what he knew.

---

# Ecliptix — Same Number Twice
## Chapter Five: The Spotting Mound

The mound at the end of the runway was a heap of earth left over from some construction work decades ago, grassed over now, with a gravel path up one side, a few benches, a sausage kiosk that opened at weekends, and, on a clear Sunday in November, forty or fifty people with cameras.

The Professor arrived at a quarter past ten, as he always did, with the telescope in its long canvas bag over his shoulder, as he always did. He set it up at the north end of the mound, where the ground was flattest and the view down the approach was best. He was sixty-one. He had been coming here twice a year for ten years, in spring and in autumn, and the regulars nodded to him the way regulars nod to anyone who comes often enough to have a place.

He liked the place for its own sake. That was the part nobody at home believed, and it was true. He liked the aircraft. He liked the way they appeared as a light in the haze over the hills, and became a shape, and then a particular aircraft with a name painted on its nose, coming down the glide path at the end of a long journey with its gear down and its flaps out, slow and heavy and certain. He liked that you could know exactly where one had been and where it was going. Hardly anything else in his working life came with that.

A Swiss A220 lifted off the far end and climbed out over the trees, thin and quick and quiet. A boy beside him with a scanner radio said its registration out loud to nobody, pleased with himself. The Professor wrote it down too, in a small notebook he kept for the purpose.

The Gardener arrived at ten forty with a thermos.

He came up the gravel path slowly, a broad man in a waxed jacket, with binoculars on a strap and a paper bag from the bakery in the village, and he stood next to the Professor's telescope as if he had happened to choose that spot, as he had happened to choose it twenty times before.

"Morning," the Gardener said.

"Morning."

"Busy?"

"Quiet. A pair of A220s. A 777 freighter about twenty minutes ago."

"Whose?"

The Professor told him. The Gardener nodded, poured coffee into the thermos lid and handed it over without asking, and the Professor took it without thanking him, and that was how it had been for ten years.

Neither of them had a phone. Neither had brought a colleague. Somewhere in the car park, perhaps, there were people whose job it was to know where each of them was; the Professor had never asked, and the Gardener had never mentioned it. Officially, if officially had ever come into it, they were two retired civil servants with a shared hobby who had met here by chance a decade ago and fallen into the habit of a Sunday chat. Nothing was written down. Nothing said here had ever been repeated anywhere, in either capital, in a form that could be traced back to this hill. That was the whole value of it.

An Airbus A350 appeared in the haze, a long grey wing with its lights on, and they watched it in silence all the way down: the faint sway as the pilot corrected for the crosswind, the puff of smoke from the tyres, the reversers opening with a roar that reached them a moment late.

"Nicely done," the Gardener said.

"Bit of a crab on it."

"He fixed it."

They watched it roll out and turn off.

"I had a letter," the Gardener said.

The Professor drank his coffee. "So did I."

"From the people with the cellar."

"Mm."

A business jet came in fast behind the A350, small and white. The boy with the scanner said its registration.

"I read it twice," the Gardener said. "My people read it more than that. They didn't like it."

"Mine neither."

"They wanted to know whether you'd had the same letter."

"Mine wanted to know if you'd had yours first," the Professor said, and the Gardener laughed, once, quietly.

They stood there. Below them a tug was pushing a regional jet back from a remote stand, the little vehicle bent nose to nose with the aircraft like a dog pushing a ball.

"It changes the arithmetic," the Professor said.

"Does it?"

"You know it does."

The Gardener ate a piece of pastry out of the bag and brushed the crumbs off his jacket. "Here is the arithmetic as I've always understood it," he said. "Tell me if yours is different. We will never take it."

"No."

"Neither will you."

"No."

"And everyone else must believe that we might."

The Professor looked through the telescope at nothing in particular, at the haze over the hills where the next aircraft would come from. "That's the arithmetic."

"Has it changed?"

"The first two lines haven't."

"Good," the Gardener said. "Then neither has the third."

A Lufthansa A321 came in. They watched it. The Professor wrote down its registration. His hand was steady. He noticed that he had wanted to check whether it would be.

"The trouble with the fence," the Professor said, when it had landed, "is that it only stops people who walk."

The Gardener did not answer immediately.

"Somebody who doesn't need to cross the water," the Professor said. "That's what the letter means. Not you. Not us. Somebody who can sit in a kitchen and reach it from there."

"I understood the letter."

"Then you understand that everything we've done for twenty years assumes the only way to that room is across the strait."

"I understand," the Gardener said, "that for three weeks the only thing that matters is that nobody looks at that room any harder than they already do." He turned his binoculars on a parked freighter on the far apron, for something to do with his hands. "Your people and mine have spent a long time making it the most dangerous place on Earth to look at. Let's not stop now."

"Louder," the Professor said.

"Louder. For three weeks."

"An exercise."

"We had one planned for the spring. It can come forward." The Gardener lowered the binoculars. "My minister has a speech on Thursday, at a dinner. He'll say something unfortunate about semiconductors."

"Then mine will be offended on Friday," the Professor said. "And there will be a trade measure. Something on rare earths. Unpleasant. Reversible."

"And the newspapers will write that tensions in the strait are at their highest in years."

"And the people in Hsinchu will say that, given the tensions, they're bringing their migration forward. And everyone will nod."

"And nobody will wonder why."

They stood with that for a while. It was not a pleasant thing to agree on, and the Professor did not pretend to himself that it was. Somewhere a fisherman would be told he could not go out because of the exercise. Somewhere a trader would lose money on the rare earths. Somewhere a family on the island would sit up later than usual watching the news, frightened by a confrontation being staged, for three weeks, a little louder than usual, to keep them safe from something they would never hear about.

"Do you ever think," the Gardener said, "that we're the only two people who are honest about it?"

The Professor considered this.

"We aren't honest about it," he said. "We're honest with each other. On this hill. Twice a year."

"That's something."

"It's something."

A flock of starlings went over, low and loose, and the Gardener followed them with his binoculars. It was the only time the Professor had ever seen him look at anything here that wasn't an aircraft.

"The key itself," the Professor said. "The one that's loose."

"Yes."

"If it goes to one of us."

"It won't."

"If it did."

"Then the room fills with soldiers from both sides," the Gardener said, "and the officers in Tokyo and Montreal and wherever else sign their little message, and every phone on Earth stops trusting itself, and you and I go back to counting on our fingers." He shrugged. "Nobody on either side wants that. And nobody who has it would dare sell it to us. Who would? Everybody's afraid of us. That's what we're for."

He said it lightly, and the Professor laughed, and then stopped laughing, because the sentence went on sitting in the air after it had been said.

*Nobody who has it would dare sell it to us.*

He had built a career on that sentence, or sentences like it. Everybody's afraid of us. Keep them afraid, and the dangerous things stay out of the dangerous places. It had always seemed the most useful truth he knew. He looked at it now and saw its other side, the side that faced away from both capitals, out toward everyone else. If nobody dared sell it to the giants, whoever had it would sell it to somebody who wasn't one.

He nearly said so. He looked at the Gardener's broad, calm face, watching a Swiss A320 begin its take-off roll, and decided the Gardener had seen it too, and that saying it aloud would change nothing except that they would both have to carry it down the hill knowing the other knew.

"Three weeks," he said instead.

"Three weeks."

They watched the A320 climb out. The Gardener folded the top of the bakery bag over twice, put it in his pocket, and screwed the lid back onto the thermos.

"Spring, then," he said.

"Spring."

"Look after your roses."

"I don't have roses. You have roses."

"Then look after mine," the Gardener said, and went back down the gravel path the way he had come, slowly, binoculars bumping against his chest, and did not look back, because he never had.

The Professor stayed until one, as he always did. He logged nineteen more aircraft. A KLM Embraer from Amsterdam. An Edelweiss A350 back from somewhere warm. An Emirates 777 that came in so heavy and slow it seemed to hang in the air, the whole mound falling quiet to watch it. He wrote each registration in the notebook in his neat hand, and when he packed the telescope away he found he felt, on balance, something like hope. The letter had been answered. Both capitals would do their part. The people in Hsinchu had their cover and their date. The vendors had been briefed. In three weeks the broken key would be a dead key, the fence would still be standing, and nobody would ever know how close it had come.

It was, he would think later, the last time for a while that he felt like that.

---

That evening, nine and a half thousand kilometres east and several kilometres up, Ecliptix watched four messages leave a server in Geneva.

They were short and polite and in plain text, which was its own kind of arrogance. Each went to a different address. Each described, in two careful sentences, a unique digital asset of limited duration, and offered a sealed bid with a stated minimum, closing in thirteen days. Each carried a small line at the bottom: *Vetted. No affiliation with major state actors.*

Ecliptix followed all four to where they landed. A broker in Dubai acting for a family that owned three telecoms companies. A ransomware group's quartermaster in a flat outside Bucharest. A government in the middle rank of the world's powers, through a front company in Singapore.

The fourth landed in a void.

Ecliptix could see the shape of it, as it always could: a bounded region, like a hole cut cleanly out of the substrate's map, somewhere in a city it could name only to within a few streets. It could see the message go in. It could not see who read it.

It had seen a shape like that once before. Not this one. One built the same way.

"Is that him?"

Timeless was in the doorway of the lounge, barefoot, having woken without knowing why.

"I don't know," Ecliptix said. "It's built the same way. That's all I can tell you. I can see where the walls are. I can't see in."

Timeless came and sat on the floor under the map, knees drawn up, and they watched the hole together for the rest of the night, and neither of them said what both of them were thinking: that the fence had done exactly what it was built to do, and sent the key away from the giants, toward the one bidder nobody could see.

---

# Ecliptix — Same Number Twice
## Chapter Six: Provenance

"Here's what frightens me," Ecliptix said, over breakfast.

Timeless looked up from the toast. Ecliptix rarely began a sentence that way.

"In thirteen days someone will own the old key outright. Not rent it. Own it. They'll have it for perhaps two weeks before it's revoked, and they'll have paid a great deal for it, so they'll want to use it for something worth the price." The galley window showed the tracks of the auction messages, four faint lines, one ending in a hole. "The most valuable thing you can do with the old key, in the last weeks of its life, is make the new one."

"You can't make the new one. That's the ceremony."

"You can make a new one. Anyone can generate a key. What you can't do is make the world believe it's the real successor." Ecliptix put an image on the window: two certificates side by side, the same shape. "When a root is replaced, the old root usually signs the new one. It's a handover: the outgoing key vouching for the incoming one. Vendors check that signature. It's part of how they know the new root is legitimate."

Timeless saw it. "And the old key's broken."

"So whoever buys it can sign their own successor. It will carry a perfect signature from the old Root. They can publish it on the morning of the ceremony, with a statement that the Consortium has been compromised and that this, not whatever comes out of Hsinchu, is the true Root. Half of that statement would even be true."

"Would anyone believe it?"

"They don't need everyone to believe it. They need enough people to doubt. Some vendors hesitate. Some governments that resent Hsinchu's arrangements see an opening and say they'll consider both. A few million devices take the wrong one. Then there are two roots, and nobody quite knows which their phone trusts, and the thing that made the Root worth anything, that everybody agreed on it, is gone." Ecliptix let the two certificates sit. "Nobody has to enter the theatre. They only have to make the audience argue about which play they're watching."

Timeless put the toast down. "Does the Consortium know this?"

"They've thought of it. They've arranged to give the vendors the new Root's fingerprint privately, through channels they trust. It's a reasonable plan. It's also a plan that happens behind closed doors, and whoever buys the key will be very good at saying so."

Timeless thought about it for a long time. The toast went cold.

"What would make you believe a key?" Ecliptix asked.

"Me?"

"You. Not a vendor. You."

"I'd want to see it made," Timeless said, without having to think, and then sat very still, because the sentence had come out finished, the way a loaf comes out of a tin.

"Go on."

"Not behind a door. In front of everyone. On camera. With people there who don't work for the Consortium and don't work for either of the big two. And they'd have to say beforehand, out loud, what it'll look like. Not the number; they can't know the number yet. The way. 'The real one is the one that's made in this room, on this day, in front of these people, and read out loud by them. Anything else isn't, however it's signed.'" Timeless was talking faster now. "Then when the fake turns up, it doesn't matter how good its signature is. Everyone already knows what the real one looks like. It's the one they watched rise."

Ecliptix said nothing for a moment.

"Who tells them?" it asked.

"Not you."

"No."

"And not me. Not as—" Timeless gestured at the galley, the ship, all of it. "I'm not walking into Hsinchu as a stranger who knows things nobody should."

"Then who?"

Timeless thought about two padlocks on a steel cage. About a woman who had found six impossible boards and written to the right people first and told everyone else nothing. Whose whole trade was knowing where things had been made.

"Ruth," Timeless said.

---

Second Rack B.V. opened at eight. Timeless arrived at ten past, on foot from a tram stop on the Waalhaven, in a raincoat that Ecliptix had made that morning and then, at Timeless's insistence, made worse, so that it looked like a raincoat someone had owned for a few years.

The warehouse smelled of dust and solder and coffee. A young man with a lanyard looked up from a test bench and said they did trade sales mostly, but if it was a small order they could help. Timeless said it was a small order. One board, for a home lab. Verified genuine, if possible.

"Ruth," the young man called over his shoulder. "Retail."

She came out of the office with a mug. She was shorter than Timeless had expected, and more tired, with reading glasses pushed up into grey hair and the air of someone who had not been sleeping well for a reason she did not intend to discuss with customers.

"Home lab," she said. "What are you running?"

Timeless had prepared an answer, with Ecliptix's help, and gave it. Ruth listened, asked two sharp questions, went to a rack, and came back with a board in an antistatic bag. Green sticker on the corner: VERIFIED GENUINE, a date, her initials.

"That one's from a bank in Utrecht," she said. "Three years old. Fan's been replaced. It'll outlive you."

"How do you know it's genuine?"

She looked at Timeless over her glasses for a moment, as if deciding whether the question was serious. Then she put the board down on the counter and, because she was who she was, explained. The chip. The certificate. The chain up to the Root, the frame on the wall above the bench, which she nodded at. And then the log.

"Most people stop at the signature," she said. "If the maths checks out, they think it's real. But the maths only tells you a key was used. It doesn't tell you anyone saw it used. The log tells you that. Every honest signature from the Root gets written down where the whole world can read it. If it's not written down, I don't care how good the maths is. I don't sell it."

"That's why the sticker's worth more."

"That's why the sticker's worth more." She rang the board up. "Cash or card?"

"Cash." Timeless counted it out, and while doing so said, as if it were nothing much, "I saw the thing about Taiwan. The new key."

Ruth's hands stopped for half a second on the till. Then went on.

"The post-quantum ceremony," she said. "Yes. Everyone in the trade's talking about it."

"Is it a big deal? Changing the key?"

"It's a very big deal. It's the most important number in the world, and they're swapping it for a different one in two weeks." She handed Timeless the change. "They'll manage. They're careful people."

"How does everyone know the new one's real?" Timeless asked. "I mean, how does my board know? Does the old key sign the new one, or something?"

Ruth looked at Timeless properly then, weighing.

"That's normally how it's done," she said slowly. "The old one vouches for the new one."

"So the new one's only as good as the old one."

"In a way."

Timeless put the change in a coat pocket, picked up the bag with the board in it, and said, in the tone of someone thinking aloud on the way out of a shop, "If it were me, I wouldn't trust a handover. I'd want to watch it. I'd want them to make the new one in front of everyone, people who aren't them, and say beforehand, out loud, that the real one is whatever gets read out in that room on that day. Nothing else counts. Then nobody can argue about it afterwards." A shrug. "Like your log. Doesn't matter how good the maths is. If nobody saw it, you don't sell it."

Ruth did not say anything at all.

"Anyway," Timeless said. "Thanks for the board."

"Wait," Ruth said.

Timeless waited at the door.

She looked at Timeless for a long moment: the worn raincoat, the cash, the question that had been a little too good. Behind her, through the open office door, Timeless could see the steel cage, the two padlocks, the masking tape.

Whatever she was going to ask, she didn't ask it.

"Mind the step on the way out," she said. "It's loose. I keep meaning to fix it."

"I will," Timeless said, and minded the step, and went out into the rain without looking back, and caught the tram from the Waalhaven, and was, by the next stop, nowhere at all.

---

Ruth stood at the counter after the door closed, holding her mug, which was empty.

"Weird customer," Joost said.

"Mm."

"Bit of a know-it-all."

"Mm." She went into the office, shut the door, sat at the desk, took out her phone, and found the number Tsai Yu-Ching had given her twelve days ago, in a reply as plain and careful as Ruth's own email had been. *Thank you. We have confirmed your finding. It is serious. We ask you to hold it in confidence while we act. If you need to reach me, call this number at any hour.* Ruth had not called it. A week later the announcement about the accelerated ceremony had gone out, and Ruth, who was not stupid, had read it three times and understood that she had been right to be frightened.

It was half past four in the afternoon in Hsinchu. She called.

Tsai answered on the first ring. Her English was precise and a little formal. She sounded as tired as Ruth felt.

"Ms Abara."

"Ruth. Sorry to ring out of the blue. I've been thinking about your ceremony."

"Yes?"

Ruth explained. She did it the way she explained things to Joost: plainly, in order, checking each step held before going on to the next. The handover signature. What it would be worth if the old key was not as safe as everyone had always believed — "I'm not asking you to tell me whether it is," she said, "I'm saying if" — and what someone could do with it in the last weeks of its life. A rival root. A statement. Doubt.

Tsai did not interrupt. When Ruth paused there was a silence on the line long enough that Ruth thought she'd been cut off.

"We have considered this," Tsai said finally. "We intend to give the fingerprint to the vendors privately."

"Behind closed doors."

"Through secure channels."

"Which nobody can see," Ruth said. "So when somebody says your channels are compromised, nobody can check. It's your word against theirs."

Another silence.

"What would you do instead?" Tsai asked.

"Do it in front of everyone. You livestream it already. But this time say beforehand, publicly, in writing: the only legitimate new Root is the one generated live in this room, on this date, in front of these named witnesses, and its fingerprint will be read aloud by every one of them. Get the vendors to sign up to it in public too: they'll ship that one and nothing else. And say, in so many words, that any other successor, however it's signed, is not legitimate. You don't have to say why." Ruth found her mouth had gone dry. "Then if a rival turns up, it's dead before it lands. Everyone already knows what the real one looks like. They're going to watch it being made."

She waited.

On the other end, in Hsinchu, Tsai Yu-Ching laughed. It was short and surprised, and it did not sound happy or unhappy.

"I'm sorry," Tsai said. "It's only that we've been in meetings for nearly two weeks, the seven of us and the lawyers, and that is the oldest idea we have. It's why the ceremonies exist. We never had to say it out loud, because nobody ever doubted the old key." A pause. "Where did you get it?"

Ruth thought of the raincoat. The cash. *Like your log.*

"A customer," she said. "Thinking aloud."

"Then your customer is cleverer than my committee."

"Most of my customers are cleverer than me. That's why I check everything."

"I'll take it to them tonight," Tsai said. "Ruth. Thank you." And then, after a moment, in a different tone, as if she had decided something: "We'll need independent witnesses for this. People who don't work for us, from the trade, from many countries. People the trade trusts because they check things. Would you come?"

Ruth looked through the office window at the cage at the back of the warehouse, and the six boards in it.

"To Taiwan?"

"In two weeks. We would pay your travel. You would be under embargo until our post-mortem, like the rest of us. Your name would be on the published list of witnesses." Tsai hesitated. "I should tell you honestly that it means your name will be public. In connection with this."

Ruth thought about it for perhaps four seconds, which was longer than she usually thought about anything.

"Yes," she said. "I'll come."

---

The committee met that night: seven faces on seven screens and two lawyers who asked to be on mute. Mori listened to Tsai read out Ruth's proposal, nodded slowly at the end, and said, "Yes. Obviously. Why didn't we think of it?" and the woman in Santiago said, "Because we were frightened, Hiroshi, and frightened people close doors," and nobody disagreed.

The notice went out three days later. It was called *Ceremony 31: Protocol and Witness Notice*, and like everything the Consortium published it was very dull. It set out the date and time. It said the ceremony would be livestreamed in full. It listed twelve independent witnesses by name and affiliation, from nine countries: auditors, academics, two journalists from technical publications, a hardware engineer from Lagos, a log operator from Toronto, and, eleventh on the list, *R. Abara, Second Rack B.V., Rotterdam (independent hardware verification)*. It said that the fingerprint of the new Root would be read aloud, in full, by each of the seven Crypto Officers and each of the twelve witnesses. It said that the platform and device vendors listed in the appendix had committed to distribute only the Root whose fingerprint was read in that room on that day.

And it said, in one sentence near the end that several journalists would later quote: *No successor root produced by any other means, howsoever signed, will be recognised by the Consortium or by the undersigned vendors.*

Within a day, nineteen vendors had published short statements agreeing. Both great capitals, through spokespeople, welcomed the Consortium's commitment to transparency, each implying the other had made it necessary.

A columnist in a financial paper called the notice "unusually emphatic for so technical a document". Nobody else noticed anything.

---

Joost printed the witness list and stuck it on the wall above the test bench, next to the frame with the Root's public key in it, and drew a ring around Ruth's name in red marker.

"You're famous," he said.

"I'm eleventh."

"Famous eleventh."

Ruth looked at her name on the paper for a while. She was proud, a little, and she let herself be, a little. But she found she did not like seeing it there, in print, next to the name of her business and her city, on a list anyone in the world could read. She did not know why. She told herself it was only that she had spent fourteen years being somebody nobody needed to notice.

In Antwerp, at about the same time, the Accountant forwarded the same list to Pieter Vos without comment, with the eleventh name highlighted in yellow.

---

# Ecliptix — Same Number Twice
## Chapter Seven: What It Costs

Pieter looked at the yellow line on the witness list for most of an evening.

He knew what it meant. Eleventh of twelve. A refurbisher from Rotterdam, in a room in Hsinchu, in front of a camera, reading out the most important number in the world. In ninety days, when the Consortium published whatever it published afterwards, she would be the person who had found the boards. Her name would be on it. Journalists would call her. She would tell them about a pallet from Ghent, and the liquidator in Ghent would tell them about a broker, and the line would run, the way lines did, along the quay to a dentist's on the Kattendijkdok.

Or it wouldn't, because nobody believed a woman who sold counterfeit hardware.

He rang the Accountant at nine.

"Go ahead," he said.

"Quietly."

"Quietly."

He drew a line in the green ledger, under nothing, and went home, and slept, and was surprised by how well.

---

They came at six in the morning.

Ruth heard the van before the knock. She had stayed late doing invoices and slept on the office couch, which she did more often than she admitted to her sister. A heavy engine in the yard. Doors. Then a fist on the roller shutter and a voice, in Dutch: customs, open up, we have a warrant.

She opened up.

Five of them. Two in customs jackets. Three in plain clothes from the fiscal investigation service. A woman in her forties held out a warrant on a tablet and said her name, which Ruth forgot at once.

"What's this about?"

"Importation and sale of counterfeit goods. Fraudulent certification. You'll want a lawyer."

"I verify things. That's my whole—"

"Then you'll want a good one."

They were polite. That was the worst of it. They photographed everything. They pulled drawers. They boxed four years of invoices. They took her laptop, the bench computer, the backup drives. Joost arrived at half past seven and stood in the yard in his coat with his mouth open, and a customs officer took his name and told him to go home.

At the back, a man in plain clothes found the cage.

He stood in front of it for a long time. Two padlocks. Six boards. Masking tape. DO NOT SELL. DO NOT MOVE. R.

"Open this, please."

She opened it. He photographed the boards. He photographed the tape. He read the serials aloud to a colleague, who checked them against a printed list.

The serials were on the list.

"I found those," Ruth said. "I found them. I reported them. To the Consortium, in Taiwan. In writing. Weeks ago."

"Reported what?"

And there it was. She had promised. Embargo. She could say she had found something wrong with six boards. She could not say what. She could not say why it mattered. She could not say the word Root in a room full of investigators whose files, she knew, would be read by forty people before the week was out.

"Suspected counterfeits," she said. "I reported suspected counterfeits."

"To a consortium in Taiwan. Not to us."

"To the people who could—"

"Not to us," he said again, gently, and wrote it down.

They showed her some of it at the station that afternoon. Invoices from Meyvaert in Ghent, on Meyvaert letterhead, for two hundred and ten boards over two years, each line marked *recert.*, which in the trade meant re-certified, which here meant faked. Bank transfers. A spreadsheet, apparently from her own laptop, of sales to a hosting firm in Poland, with the boards' serials beside each line. Emails between her and someone at Meyvaert, in a style a little like hers, about pricing *the special stock*.

She had never seen any of it.

"These aren't mine," she said.

"They were on your laptop."

"Then someone put them there."

The woman in her forties looked at her for a long moment, with something that might have been sympathy and might have been professional patience.

"Ms Abara," she said. "Everybody says that."

---

They held her overnight. She was questioned twice. She asked for a lawyer, and her sister found one, a young man with a good suit and a bad cold, who told her not to say anything about Taiwan, which she had not been going to.

She was released the next evening without charge. Under investigation. Not to leave the country without notice. Her stock seized as evidence. The warehouse sealed. Her business accounts frozen pending inquiry.

By the time she reached her sister's flat in Schiedam, the trade knew. Someone had posted on a forum. Someone had forwarded it. *Second Rack raided — counterfeit certs.* Of all the things that could be said about a firm whose only product was trust, it was the one that could not be unsaid. Her three biggest customers had emailed by midnight. Polite. Regretful. Suspending orders pending the outcome.

The outcome would take a year. She knew that. She knew, sitting on Grace's sofa with a cup of tea she wasn't drinking, that whatever the outcome was, Second Rack was finished. Nobody bought a green sticker from a verifier who had been raided for fakes. Not if she was cleared. Not ever.

Fourteen years. A van, a loan from Grace, a theory about good hardware being thrown away.

"You'll start again," Grace said from the kitchen door.

"Maybe."

"You will. You're you."

Ruth didn't answer. She was thinking about a customer in a worn raincoat who had paid in cash. And about the second email she had sent that Tuesday morning, to Ghent, asking for paperwork on six serials. A routine request. She had sent a dozen like it every year.

---

"I can make it honest," Ecliptix said.

The ship was over the North Sea again, as it had been the night of the bread. Below, the lights of the Maasvlakte. Somewhere inland, a sealed warehouse in the Waalhaven, a padlock on the roller shutter, a paper notice in two languages.

Timeless was sitting on the lounge floor, knees drawn up, and had not spoken for an hour.

"The invoices are forgeries," Ecliptix went on. Its voice was not steady. Timeless had heard that voice unsteady perhaps four times in all their years. "Made five days ago, on a laptop in Ghent, by a man the Accountant pays. The spreadsheet was put on her machine by someone who sat in a car in her yard on Thursday night and reached her network from there. I know every file. I know every keystroke. By morning the forgeries could be what they were before he touched them, and the investigators would find nothing but her own honest books and the report she sent to Hsinchu. Or I could go back four days, and the man in the car would have a flat tyre on the motorway, and none of this would have happened."

Timeless didn't answer.

"I've watched her for three weeks," Ecliptix said. "She did everything right. Every single thing."

"I know."

"Then let me."

Timeless looked up. It took a moment to understand what was being asked, and who was asking. In all their time it had nearly always gone the other way: Timeless wanting to reach out, Ecliptix laying out the cost. Ecliptix had never once asked permission to do something gentle.

"You'd be altering evidence," Timeless said slowly. "We did that once. You called it fraud. You made yourself say the word."

"It would be restoring evidence. The forgery is the fraud."

"I know."

"It would be the truth."

"I know." Timeless pressed both palms flat against the floor, as if the ship might tilt. "It would be the truth, made by you, overnight, in a file in Rotterdam. And the man who forged those invoices would come in on Monday and find his work gone. He'd tell the Accountant, and the Accountant would tell Pieter, and Pieter would sit in his office and do his arithmetic and come out with the only answer there is. Something impossible is protecting Ruth Abara."

Ecliptix was silent.

"And then she isn't a witness anymore," Timeless said. "She's a flag. The one place in the world where a hidden hand showed itself. And whoever bought that key is sitting in a hole you can't see into, and you told me what holes like that are for. The people who build them want to find the hands behind the curtain. That's the Benefactor's whole game. You'd be painting a target on her and calling it a rescue."

"That's true," Ecliptix said quietly. "It's also convenient."

"I know it's convenient. That's why I hate it." Timeless's voice cracked on the last word and kept going anyway. "And it isn't the only reason. If you fix this one, what about the next? The four thousand boards? The clinic that bought one? Tsai, when her name goes in the post-mortem? Where does it stop? I said no to you three weeks ago. I said the Root has to be something people hold up themselves. I didn't say it'd be easy for them. I didn't say it'd be fair. I said it because I thought it was true. If I only believe it until it costs someone I like, I never believed it."

The ship hung in the dark. Far below, a ferry was coming in from Harwich, the same one, perhaps, as on that first night.

"You're right," Ecliptix said at last. "I think you're right. I want very much for you to be wrong."

"So do I."

"Then I won't."

"Not tonight," Timeless said. "I don't know about ever. I don't know if there's a later where it's safe to help her. Maybe there isn't." A breath. "I'm not going to tell you it'll be all right. I don't know that."

"No."

They sat with it. It did not get lighter.

---

Tsai rang Ruth on the second evening, at Grace's flat.

Ruth knew why before she answered. She could read the lawyers' minds from Schiedam: a witness under criminal investigation for counterfeit hardware, on a published list, reading out the fingerprint of the new Root. Whoever was waiting with the old key could not have asked for a better gift. *The Consortium's own witness is a counterfeiter. Ask yourself who else they've trusted.*

"I'm so sorry," Tsai said. Her voice was hoarse. "The committee met this afternoon. The lawyers—"

"Take me off," Ruth said.

"Ruth—"

"Take me off. It's the right call. I'd make it. If I were you I'd have made it this morning." She found she was gripping the phone hard enough to hurt. "Don't make the ceremony about me. That's the only thing I'm asking. Don't give them a reason."

On the other end there was a long silence, and then a sound Ruth could not place until she understood that Tsai Yu-Ching, the precise, dry woman from Hsinchu, was crying, very quietly, and trying not to.

"It was my idea," Tsai said. "To ask you. I put your name on the list."

"It was my idea to say yes."

"They will clear you. When the post-mortem is published. Everything you sent us is dated and encrypted. They'll see you reported it weeks before—"

"Maybe," Ruth said. "In a year. When nobody's reading." She closed her eyes. "It's all right. It's not all right. But you've got a ceremony to do. Do it properly. That's what I want."

The amended notice went out the next morning. Eleven witnesses. A line at the bottom: *One witness has withdrawn for personal reasons.* Nobody noticed.

---

The auction closed at noon on the Thursday, three days before the ceremony, Geneva time.

Four bids. The middle-ranking government's front company bid high and conservatively, as governments do. The ransomware group bid an absurd number and could not prove they had it. The family with the telecoms companies bid well, raised their bid late, and then, an hour before the close, withdrew it, for a reason Ecliptix could see and would later tell Timeless: a cousin in a ministry who had heard something and sent a frightened message. The theatre, even now, still keeping some people out.

The fourth bid came out of the void, nine minutes before the close, in a single message, for a sum larger than all the others put together.

The man with the Swiss prefix rang Pieter at a quarter past twelve.

Pieter listened. He wrote a number in the green ledger, in the right-hand column, larger than every other number in all his ledgers put together. He looked at it for a while. He drew a neat line under it.

He sent the key through the intermediary at one, in the format the buyer had asked for. The buyer acknowledged receipt with a single character.

Then he went to the window and looked at the water for a long time, and found that the feeling he had always had when a column balanced, the restful one, the one he had built his life around, did not come.

---

In Tartu, Ilmar Kask read the post about the raid in Rotterdam three times. A refurbisher. Counterfeit certificates. Six boards from a pallet out of Ghent.

He had followed the Consortium's notices. He had seen the name on the witness list, and then the amended list with one line fewer. He did not need anyone to draw the line for him.

He opened his drafts folder. The email from three weeks ago was still there, one sentence long. He read it, and then wrote, slowly, everything: the frame where the glare was lowest, the napkin in the hotel bar in Tallinn, Pieter's name, Pieter's office on the Kattendijkdok, the Thursday chess games, the two years he had known and chosen not to. He wrote that he knew nothing about the woman in Rotterdam, but that he thought she had probably done nothing wrong except find what he had found and do the right thing with it, which he hadn't.

He sent it to security@ at a quarter to one in the morning, Tartu time, and sat in the dark in the second bedroom with his drives on their shelves around him, and waited to feel better, and didn't, and hadn't expected to.

---

# Ecliptix — Same Number Twice
## Chapter Eight: Ceremony

Mori forwarded the email to Tsai at five in the morning, Hsinchu time, with one line above it: *Read this before we go down.*

She read it in her hotel room near the science park, sitting on the edge of a bed she had not slept in. It was long and badly punctuated and written by someone who had not slept either. A frame where the glare was lowest. A napkin in a hotel bar in Tallinn. A name, and an office on a quay in Antwerp. *I think she probably did nothing wrong except find what I found and do the right thing with it, which I didn't.*

She read it twice. Then she rang Mori.

"This clears her," she said.

"It helps her," Mori said. "The lawyers have it. They'll give it to the Dutch when the post-mortem is ready, along with her report and everything else. Not before. The embargo binds us too, and a leak today would be the worst thing that could happen to her or to us." He paused. "It will help. It will not be quick. And it won't give her back her business."

"No."

"Yu-Ching. Get dressed. We go down at nine."

---

The successor root appeared at eight fifty-two.

It arrived everywhere at once, which was the point. A post on the monitors' mailing list. A message to forty technology journalists. Uploads to three code-sharing sites and a dozen forums. A certificate and a statement. The certificate was for a new root key, with a name chosen to look official. It was signed by the Root. The signature was valid.

The statement said, in good plain English, that the Hardware Root Consortium had been compromised for years; that its key had been in hostile hands; that Ceremony 31 was a performance staged to hide this; and that the attached certificate was the legitimate successor, authenticated by the genuine Root, which device makers and governments should adopt at once. It was signed with a name nobody recognised.

The first reply on the monitors' list came four minutes later, from a log operator in Toronto who was also one of the eleven witnesses and was, at that moment, standing in a corridor in Hsinchu with her phone. *Signature verifies. Either the Consortium signed this, which they have publicly said they never would, or the current Root is compromised.*

The second reply, from someone in Warsaw, said only: *Oh no.*

By nine o'clock the livestream of Ceremony 31, which in the past had drawn a few hundred viewers, most of them students and a man in Tartu, had forty thousand. By nine fifteen it had six hundred thousand. Journalists were ringing the Consortium's press office, the foreign ministries of both great capitals, and each other.

At nine twenty the first vendor posted. It was one of the largest phone makers in the world, and its statement was one line long: *Per the Ceremony 31 Protocol Notice, we will distribute only the root whose fingerprint is read aloud in Hsinchu today. No other.*

At nine twenty-three, the second. Then four more inside a minute. Then a stream of them, nineteen in all, each saying the same thing in slightly different corporate words, each pointing back at a dull document published two weeks earlier that a columnist had called unusually emphatic.

In one capital, a spokesperson told reporters that the government had full confidence in the Consortium's process and would be observing the ceremony. Twelve minutes later, in the other capital, a spokesperson said the same thing and added that it was regrettable the first capital had felt it necessary to say so.

The fence was still up. The audience had been told, in advance, which play they were watching.

The forged root went nowhere. Every device that might have taken it took its new roots from a vendor, and every vendor was waiting for voices in a room.

---

The cellar had never been so full.

Seven officers, for the first time since the Root was made: Mori, Ruiz from Santiago, Kamau from Nairobi, Arsenault from Montreal, Brandt from Frankfurt, Mehta from Pune, and Tsai. Eleven witnesses on folding chairs along one wall. The auditor from Zürich, a different one from twelve years ago, with a binder on her knee. Three cameras instead of two.

And at the end of the row, in two chairs placed side by side because there was nowhere else to put them, the observers. One from each capital. Both junior, both polished, both under instruction. They had arrived at the same moment, been taken down in the same lift, and spent the first ten minutes disputing in low voices which of them should sit nearer the officers' table, until the auditor from Zürich told them that if they did not sit down she would note their behaviour in the record. They sat. They did not look at each other. Three cameras caught all of it, and in the livestream's chat, which was moving too fast to read, someone wrote *lol even here* and was quoted, later, in a dozen newspapers.

Tsai sat at the table with her hands folded and watched them, and thought: that's it. That's the whole arrangement, in two chairs. They will never agree on anything, in front of anyone, ever. And they have both come to watch the same thing being made, and both of them will go home and tell their ministers it was made properly.

At nine fifty-eight, Mori stood.

He had a sheet of paper. He did not read from it.

"Good morning," he said, to the room and the cameras. "Before we begin, I have a statement. About an hour ago, a document was published that claims to be a successor to the Hardware Root. Under the protocol notice we published two weeks ago, it is not legitimate. It will not be recognised by us or by the vendors who signed that notice."

He paused.

"I want to say one more thing about it, plainly, because people will ask, and they deserve a plain answer. The signature on that document is valid. That tells you what you need to know about the current Root. We have known for four weeks. That is why we are here today, and not in five years. We will publish a full account of how it happened in ninety days. Today we will show you what a legitimate root looks like." He folded the paper. "First, one of my colleagues has asked to speak."

Tsai stood up.

She had not written anything down. She had thought about it all night on the edge of the hotel bed, and every version she had composed had been longer than this one.

"My name is Tsai Yu-Ching," she said. "I am a Crypto Officer of the Consortium. Our account, in ninety days, will say that the weakness began at the fourth ceremony, twelve years ago, during a power failure. A module restarted in a way it should not have, and as a result a secret that was meant to be used once was used twice. I was the officer who restarted it. I followed the procedure. The procedure was wrong, and so was the machine. But I want you to hear it from me, today, in this room, under my own name, and not read it later in a report." She looked at the nearest camera. "That's all. Thank you."

She sat down.

Nobody in the room moved. Across the table, Ruiz, who was seventy-four now and had flown twenty hours to be there, reached out and put her hand flat on the table near Tsai's, not touching, the way you might shelter a candle from a draught. In the chat, for a few seconds, nobody wrote anything at all.

Then Mori said, "Thank you, Officer Tsai," in the voice he would have used to read out a line of the script, and opened the binder, and they began.

---

It was boring. That was the point.

Mori read the script aloud, one line at a time, and the room answered. The safes were opened, each by its quorum of keys. The new modules came out of their bags, and the bag numbers were read aloud, checked against the binder, and shown to the cameras. They were new machines from a new vendor, chosen in a hurry and tested for a week by three independent labs. They did not draw their one-time numbers from a generator that could be restarted into the past; they derived them from the key and the message, so that the same number could never appear twice by accident, whatever happened to the lights. They signed with a post-quantum scheme that would still hold when the quantum computers came.

Seven smartcards went into seven readers, one at a time, each officer saying their name and their card's serial.

The lights stayed on.

At ten forty-one Mori said, "Generate," and Mehta, the officer of the day, typed the command, and the room watched the screen.

The module took nine seconds. Nobody breathed much.

Then the screen showed a fingerprint: a short summary of the new Root's public key, sixty-four characters of hexadecimal, in four rows of sixteen.

"Officers and witnesses," Mori said. "Please read."

He read it first. Slowly, in groups of four, his voice level, an old man reading numbers in a room under the ground. Then Ruiz, slower still. Kamau. Arsenault, too fast, then catching himself and slowing down. Brandt. Mehta.

Then the witnesses along the wall, standing one at a time. An auditor from London. A professor from Seoul, who read it in English and then, unasked, once more in Korean, and nobody stopped her. The hardware engineer from Lagos. The log operator from Toronto, who had been first to write *signature verifies* on the list that morning, and who read it now with her phone face down in her lap. A journalist from a technical magazine in Berlin. A researcher from São Paulo. Eleven voices, eleven accents, the same sixty-four characters.

Two million people were watching by then. Most of them understood nothing they were looking at except that something was being made, in a room, in front of them, and that everyone in the room was saying the same thing out loud. Many of them read along under their breath, in kitchens and offices and on trains, across a dozen time zones, the way people join in with a hymn they half know.

Tsai read last. She read it all, in groups of four, without looking down. When she reached the end, she said, "And on behalf of a colleague who cannot be here," and read it once more, all sixty-four characters, from the beginning.

Then she sat down, and Mori said, "Thank you. The fingerprint is recorded," and the auditor in the corner ticked a box.

---

In Schiedam it was a quarter to four in the morning.

Ruth sat at her sister's kitchen table with her phone propped against the fruit bowl and a cup of tea she had made at three and forgotten. Grace was asleep. The flat was quiet except for the fridge.

She had watched all of it. The forged root, in the forum posts. The vendors, one after another. The two observers squabbling over chairs. The old man saying *the signature is valid* in front of the whole world without flinching. Tsai, standing up.

When the fingerprint came up, Ruth read it along with them. Out loud, quietly, alone in the kitchen. All sixty-four characters, in groups of four, once with Mori and then again with every voice after him. She knew how to read a number carefully. It was the one thing she had always been able to do.

*On behalf of a colleague who cannot be here.*

She put the phone face down on the table and sat with both hands over her mouth for a while.

Her phone buzzed against the wood. Joost. *was that u?????*

She didn't answer. On the table beside the fruit bowl lay the letter from the bank, which had come the day before, and the one from the landlord in the Waalhaven, and the one from her lawyer with an estimate of fees that she had read once and turned face down too. None of those had changed. Second Rack was gone. In a year, perhaps, a report would say that she had found the boards and told the right people, and someone would believe it, and it would not bring back a single customer. She knew that. She had known it on Grace's sofa the first night.

She picked up the cold tea and drank some of it anyway.

Through the table she could hear Mori's voice, faint, reading a line of the script: the officers were signing the first certificates under the new Root, each one going into the log as it was made, where the whole world could see it.

She turned the phone back over, so she could watch.

---

In Antwerp it was a quarter to four as well. Pieter Vos stood at his window above the dentist's, in his good shoes, with the livestream on the desk behind him and the green ledger closed beside it. He had watched the forged root arrive and then watched it die, one vendor at a time. The buyer had sent nothing since the single character. He did not expect them to.

On the quay below, a grey car had been parked since Friday, with someone in it. He had noticed it on Saturday. He had not done anything about it, and he found now that he did not intend to. He stood at the window and watched the water and waited, the way he had once waited for columns to balance, for whatever came next.

---

Over the Taiwan Strait the sun came up at six.

The ship held its half-slip high above the water, and on the lounge table the traffic went on as it always had. Airliners on their wires. Fishing boats near the coasts. A warship and its polite shadow. East of the median line, the two patrol aircraft flew their racetrack, round and round, a few more of them than usual because it was the last week of the exercise. The fence was still up. It always would be. In the morning news in both capitals the story was the forged root, and the ceremony, and two observers squabbling over chairs; and under it, as always, rising tensions in the strait.

Timeless had watched the whole ceremony without moving. Now Timeless got up, stiff, and went to the window.

"Ruth Abara," Timeless said.

Ecliptix waited.

"I just wanted to say it out loud. Somewhere. The way they read the number." Timeless leaned a forehead against the glass. "She's the reason. Her and the cage and the second padlock. Nobody's going to read her name out in any room. So I wanted to."

"Ruth Abara," Ecliptix said, after a moment, and the two of them stood with it.

Below, the strait was turning blue.

"The buyer," Timeless said eventually. "In the hole."

"Gone quiet. They spent more than most countries could on a key that was worth nothing by ten o'clock, and they learned something today that I don't think they knew: what the world does when it has been told in advance what to trust." Ecliptix paused. "I've been looking at the walls of that place for three weeks. The way it's built. The way it keeps me out."

"And?"

"It's built the same way as the place you climbed into, the night we first heard the Benefactor's voice. Not the same place. The same hand, or someone who learned from it." A pause. "I don't know which. I can't see in."

Timeless nodded slowly. "So he's still out there."

"Someone is."

They let it sit. It was not a resolution, and neither of them pretended it was.

"Is it holding?" Timeless asked.

On the table, Ecliptix opened a small window onto the log: the public ledger that the whole world could read and no one could quietly edit. As they watched, a new line appeared at the bottom of it. Then another. Certificates signed by the new Root, in Hsinchu, in front of two million people, each one written down the moment it was made, where anyone could see.

"It's holding," Ecliptix said. "Watch."

So they watched it.

**— END OF BOOK THREE —**
