# UniFi USW-Pro-XG-8-PoE mount notes

Working notes: test fits, print problems, measurements taken, ideas. Date each entry.

## 2026-12-13: product images
Source: `local: inbox/usw-pro-xg-8-poe-1.png`, `local: inbox/usw-pro-xg-8-poe-2.png` (Ubiquiti marketing images). `usw-pro-xg-8-poe-3.png` is AVIF despite its name, and nothing here can open it.
- **Front:** system LED at the left, 8× multi-speed 10GbE PoE++ RJ45 (10G/5G/2.5G/1G/100M, Etherlighting), 2× 10G SFP+, reset button at the right.
- **Rear:** a single **54 V DC input** at the left (viewed from the rear). The included **external AC adapter** supplies the 155 W PoE budget. Its size is not known yet, and the power design must place it (see [04-power](../../requirements/04-power.md)).
- **Bottom:** "desktop and wall mounting". Hole positions TBD; they could locate the switch on the 2U shelf.
- Slots along the top front edge (likely vents) need to stay open.

## 2026-12-13: box contents
Source: `local: inbox/Screenshot 2026-12-13 215301.png` (Ubiquiti image of what's in the box).
- **54 V power adapter:** a large separate brick (GEAR-012). From the image it is roughly as long as the switch is wide; **measure it**.
  It has an **IEC C14 inlet**, so the supplied AC cord (C13 with a US plug) can be swapped for a short C13 cord in the rack. Its DC lead to the switch is fixed.
- **Adapter wall-mount plate:** a clip plate with 2 screw holes. It might work as a ready-made anchor on a printed panel instead of printing a cradle.
- **Switch wall/desk mount plate:** a square plate with 4 clips that the switch's bottom slides onto, plus corner screw holes. A printed shelf could copy the clip positions or screw this plate down.
- A thin square plate with an adhesive/peel tab (probably a mounting template or a cable cover; not clear from the image), and screws plus wall anchors.
- Power design impact: one large 54 V brick to house, besides the MeLE and Sodola supplies. See [04-power](../../requirements/04-power.md).
