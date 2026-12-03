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
