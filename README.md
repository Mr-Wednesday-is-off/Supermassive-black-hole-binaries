# Supermassive black hole binaries

Interactive labs about pairs of supermassive black holes. The first is **OJ 287**, a blazar whose brightness has flared in pairs about every 12 years for over a century: the leading explanation is a smaller black hole punching through a bigger one's accretion disk twice per orbit.

A sibling of the Black Hole Lensing Lab: same look, same Blender disk texture.

## OJ 287 Binary Lab

`index.html` is the whole lab in one file. Download it and open it in Chrome (it needs internet the first time, for Three.js).

- **3D orbit:** the primary's disk, the secondary's orbit drawing a rosette as it precesses, the impacts, the jet, size rings (Sgr A\*, M87\*, TON 618, Pluto's orbit).
- **Model toggle:** the 18-billion-Sun primary (Valtonen, Dey and colleagues) or the ~100-million-Sun primary (Komossa and the MOMO team).
- **Light curve:** observed outbursts against the selected model's flares, plus the disputed 2021 and 2022 events. Drag it to move through time.
- **Clocks:** Earth, host galaxy (stretched by the redshift) and a rider on the secondary (slowed by speed and gravity).
- **Impact close-up** (View → Impact close-up, the *Watch up close* button, or the I key): one disk crossing at full scale. The disk at its real thickness (340 AU), the secondary boring a tunnel through it, and the two bubbles of shocked gas swelling out of both faces, opaque at first, then turning see-through as the flare pours out. A chart tracks their optical depth against the brightness, on a clock that is linear through the punch-through and logarithmic after it, with a slow-motion window around the flare.
- **Lock-on:** click a black hole to lock the camera on it and follow it; double-click to lock and close in. The chip that appears shows how far away you are in horizon radii and has *Close in* and unlock buttons. Zoom right down to just outside the horizon (the camera can't go inside). Also View → Lock on the secondary / the primary, or the F key.
- **Barycenter** (View → Barycenter, Show → Barycenter, or the B key): the center of mass both holes circle, with the primary's own small orbit around it. Lock on it and the primary wobbles. In the 18-billion model it sits 27–139 AU from the primary's center, inside the 349 AU horizon; in the 100-million scenario it is 5.8–30 AU out, outside a 2.5 AU horizon.
- **Compare sizes** (View → Compare sizes, or the C key): both horizons side by side at true scale on one log zoom, from TON 618 down to the Sun, with M87\*, Sgr A\*, the planets' orbits and the barycenter's range. Either model.

### Real

- Masses, spin, redshift and outburst dates (Dey et al. 2018; Laine et al. 2020; Komossa et al. 2023).
- 18-billion model: every predicted flare is the paper's own (1886–2056). The 3D orbit is fitted to the paper's impact times and distances: within 9 days rms, 4% in distance (`dev/fit/fit_orbit_18b.py`).
- Disk temperatures from thin-disk theory with each camp's accretion rate (0.08 and 0.13 Eddington), blackbody colour, glow ∝ T⁴, Doppler beaming and gravitational redshift.
- Barycenter at 1/123 of the way from the primary to the secondary (the mass ratio); horizon sizes from the masses and the primary's spin (Kerr outer horizon).
- Impact physics from Valtonen et al. 2019: disk half-thickness 170 AU; impact speed √(v_orbit² + v_disk²); starting bubble radius 3.73 (c/v)^1.19 AU (13 AU at closest approach, 47 AU at the far end); gas heated to 1–2 million K; optical depth falling as radius^−7/4, so a bubble swells about 8× (near) to 18× (far) before light escapes; after that it expands at twice the impact speed and the flare fades as radius^−5/2. The lab reproduces the paper's numbers for the 2015 and 2019 impacts to within about 10%.

### Simplified or illustrative

- A precessing ellipse instead of the paper's full relativistic orbit; light travel across the orbit is ignored. The scene is drawn around the primary's center; the barycenter overlay shows the motion around the center of mass.
- No light bending: the 3D view draws straight-line light, so the disk doesn't wrap over the top of the hole. That needs per-pixel ray tracing, as in the Black Hole Lensing Lab, and is planned as Phase 3.
- The orbit's tilt to the disk (70°) and the jet's exact direction.
- Bubble growth between impact and transparency follows a smooth curve pinned to the paper's sizes and delays; the disk's interior heats with depth by a simple rule (about 20× the surface at mid-plane, as the paper's temperatures imply); turbulence in the gas is the Blender texture plus noise.
- 100-million mode: that camp published no orbit. The lab keeps the 12.06-year period, the eccentricity and the 1 : 122 mass ratio and asks what the impact picture would predict at that mass (`dev/fit/fit_lowmass_scenario.py`): it misses the observed outbursts by 0.7 yr rms, because the orbit barely precesses.

## Working on it

```
dev/lab.src.html                the source (HTML, CSS and JavaScript in one file)
dev/disk_plasma_2048x1024.webp  Blender plasma texture: density | emission
dev/build.py                    python3 dev/build.py  ->  index.html
dev/fit/                        the orbit fits behind the model numbers
```

Edit `dev/lab.src.html`, then run `python3 dev/build.py`.

## Sources

- Dey et al. 2018, [improved orbit, Tables 1–3](https://arxiv.org/abs/1808.09309)
- Laine et al. 2020, [2019 flare within 4 hours of prediction](https://arxiv.org/abs/2004.13392)
- Valtonen et al. 2019, [disk parameters from the 2015 flare](https://arxiv.org/abs/1907.11011)
- Komossa et al. 2023, [absence of the predicted October 2022 outburst](https://arxiv.org/abs/2302.11646)
- Valtonen 2024, ["No missing flare in OJ 287"](https://arxiv.org/abs/2411.00908)
- Valtonen et al. 2024, [12-hour flare of Nov 12, 2021](https://arxiv.org/abs/2405.08627)
