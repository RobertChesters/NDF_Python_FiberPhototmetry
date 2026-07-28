# NDF Python Fiber Photometry & Behavioural Video Toolkit

## 1. Project Overview

This repository is a collection of small helper scripts written to support **fiber photometry** experiments and the **behavioural video tracking** that often accompanies them. It was created by [Robert Chesters](https://www.linkedin.com/in/robert-chesters-51ab94240), whilst working at the [Neurocircuit Development & Function](https://www.dife.de/en/research/departments-and-labs/neurocircuit-development-and-function/) (NDF) laboratory at the [German Institute of Human Nutrition](https://www.dife.de/en) (DIfE).

None of these scripts are a complete analysis pipeline on their own. Instead, think of them as a toolbox of small jobs that sit *around* the major software packages neuroscientists already use to record and analyse this kind of data — jobs like splitting up long recordings, tidying up files before they go into an analysis program, or turning the finished numbers into a graph.

Some of the analyses supported by this code have contributed to a published research preprint:

> **Reference publication:** https://www.biorxiv.org/content/10.64898/2026.03.14.711800v1

If you are new to this repository, the most useful thing to know is that the folders are named with letter prefixes (`a_`, `c_`, `e_`, `f_`) that roughly indicate the **order in which you would use them** during a typical experiment — from recording, through processing, to final figures.

---

## 2. How This Fits Into GuPPy, DeepLabCut, and SIMBA

If you already run fiber photometry or behavioural tracking experiments, you'll likely recognise these three programs. This repository does not replace them — it fills in the small, repetitive gaps *before* and *after* you use them.

* **GuPPy** (Lerner Lab) is the program most labs use to turn a raw fiber photometry recording (the light signal from your sensor, plus its isosbestic control channel) into a clean, calculated **z-score** trace — a measure of how much the fluorescent signal changes over time. GuPPy needs your recording files to be organised in a particular way before it will run, and it produces its own output files (including `.hdf5` data files) once it's finished.
  * Scripts in `a_TDT` and `c_guppy_helpers` help **prepare recordings for GuPPy**.
  * Scripts in `e_figure_metric_generation` **read GuPPy's finished output** and turn it into summary numbers and graphs.

* **DeepLabCut** is a program that watches a video of an animal and automatically tracks the position of body parts (e.g. nose, torso, paws) frame by frame, producing a spreadsheet of coordinates.

* **SIMBA** (Goldberg Lab) takes those DeepLabCut coordinates and helps classify or quantify animal behaviours (e.g. how much an animal is moving).
  * Scripts in `f_video_processing_analysis` help **prepare videos before they go into DeepLabCut/SIMBA** (by cutting them into shorter clips or lowering their frame rate), and **process the coordinate spreadsheets that come out of SIMBA** afterwards.

> **In short:** `a_TDT` and `c_guppy_helpers` = before GuPPy. `e_figure_metric_generation` = after GuPPy. Part of `f_video_processing_analysis` = before DeepLabCut/SIMBA, and part = after SIMBA.

---

## 3. Script Summary Table

| Script File | Folder | Category | What it does (one sentence) |
|---|---|---|---|
| `FP_recording_TDT_ON-OFF.py` | `a_TDT` | Recording Control | Automatically runs a fiber photometry recording session on TDT Synapse software in repeating 5-minute-on / 25-minute-off cycles, over roughly 20 hours. |
| `TDT_splitSubjects.py` | `a_TDT` | Pre-processing (before GuPPy) | Splits a TDT recording tank that contains **two animals recorded at once** into two separate, single-animal recording folders. |
| `TDT_splitWindows.py` | `a_TDT` | Pre-processing (before GuPPy) | Cuts a long (~20-hour) TDT recording into the individual 5-minute recording windows it was originally captured in. |
| `createOutput_storeList.py` | `c_guppy_helpers` | Pre-processing (GuPPy helper) | Copies a template `storesList.csv` file into every recording-window folder so that GuPPy knows which signal channels to process. |
| `animate_z-score_graph.py` | `e_figure_metric_generation` | Post-GuPPy Analysis | Turns a GuPPy z-score result into a moving video that draws the trace on screen in real time, second by second. |
| `extract_meanZ_behaviour.py` | `e_figure_metric_generation` | Post-GuPPy Analysis | Calculates the average z-score signal during specific, already-labelled behaviours (e.g. eating, drinking) versus all other time. |
| `graph_20hour_zScore.py` | `e_figure_metric_generation` | Post-GuPPy Analysis | Processes a whole week of GuPPy results for a group of animals and produces individual and group-averaged z-score graphs across conditions (fed, fasted, high-fat diet). |
| `representative_concatinated_zScore.py` | `e_figure_metric_generation` | Post-GuPPy Analysis (Figures) | Produces a single, publication-style graph of one animal's entire z-score trace across a whole recording session, labelled by time of day. |
| `ffmpeg_splitVideos.py` | `f_video_processing_analysis` | Video Pre-processing (before DeepLabCut/SIMBA) | Cuts a long behavioural video recording into the same 5-minute windows used for the fiber photometry recording. |
| `Video_reduce_fps.py` | `f_video_processing_analysis` | Video Pre-processing (before DeepLabCut/SIMBA) | Reduces a video's frame rate down to 1 frame per second, making files smaller and faster to process. |
| `SIMBA_extract_kinematics.py` | `f_video_processing_analysis` | Post-SIMBA Analysis | Reads body-position coordinates exported from SIMBA and calculates how far an animal's torso moved between each tracked frame. |

---

## 4. Detailed Guide per Script

> **Before you start:** These scripts are not run by typing options into a command window — instead, each one has a few lines near the top (usually a "path" or folder location) that you edit directly in the script itself before running it. Open the script in any Python editor (e.g. **Spyder**, **VS Code**, or **IDLE** — all free to install) to change these lines. Folder paths shown in the scripts are examples from the author's own computer, so you will always need to replace them with your own.

### 4.1 `a_TDT/FP_recording_TDT_ON-OFF.py`

**What it does:** This script directly controls the TDT Synapse recording software during data collection. Rather than a person needing to sit and manually start/stop each recording, this script automatically waits 30 minutes (a habituation period, letting the animal settle after being connected), then repeatedly starts a 5-minute recording, pauses for 25 minutes, and repeats this cycle 41 times — building up a full ~20-hour recording session made of short repeated snapshots. This is useful for studies (such as fasting/feeding studies) where you want data at regular intervals across a full day/night cycle rather than one continuous recording.

**Input requirements:** No input files. You need a computer running **TDT Synapse** software, connected to your recording hardware, with an experiment already set up and named in Synapse (the script refers to it as `FP4_Fed`).

**Step-by-step Execution Guide:**
1. Make sure your animal is connected to the fiber photometry rig and TDT Synapse is open and ready.
2. Open the script and change `EXPERIMENT = 'FP4_Fed'` (line 11) to match the exact name of your experiment as set up in Synapse.
3. Save the file.
4. Run the script from the TDT Synapse Python API.
5. Leave the computer running — the script will manage starting and stopping recordings on its own and print progress messages as it goes.

**Expected Output:** A series of 41 short recordings saved by TDT Synapse in its normal recording location (this script does not move or rename files — it only starts and stops the recording process). Progress and timing information is printed to the command window as the session runs.

---

### 4.2 `a_TDT/TDT_splitSubjects.py`

**What it does:** If you recorded two animals at the same time on the same TDT rig (Subject "A" on the left, Subject "C" on the right, as is common in dual-fiber setups), the raw recording contains both animals' signals mixed together in one folder. This script uses TDT's own `TankManager` tool to split that recording into two clean, separate folders — one containing only Subject A's channels (`405A`, `465A`), and one containing only Subject C's channels (`405C`, `465C`) — so each animal can be processed independently afterwards (e.g. in GuPPy).

**Input requirements:** A folder of raw TDT recording "tanks" (the folders TDT Synapse creates automatically when recording), and a working installation of TDT Synapse (which provides the `TankManager.exe` tool this script calls).

**Step-by-step Execution Guide:**
1. Make sure TDT Synapse is installed at the expected location on your computer (edit line 10, `software_location`, if it's installed somewhere different).
2. Edit line 11 (`path`) to point to the folder containing the recordings you want to split.
3. Save the file.
4. Run the script by typing `python TDT_splitSubjects.py` in a command window opened in that folder, or run it via your Python editor.
5. Wait for the command window to print "All subjects complete" — this can take a while depending on how many recordings you have.

**Expected Output:** A new `split` subfolder containing two new recording folders per original recording — one prefixed `A_` and one prefixed `C_` — each containing only that animal's signal channels, ready for further processing (e.g. with `TDT_splitWindows.py` or directly in GuPPy).

---

### 4.3 `a_TDT/TDT_splitWindows.py`

**What it does:** For 20-hour recordings made of many 5-minute-on/25-minute-off windows (see `FP_recording_TDT_ON-OFF.py`), this script cuts the single long TDT recording into its individual 5-minute segments, saving each one as its own separate file. This makes each recording window small enough to process individually in GuPPy, rather than working with one enormous file.

**Input requirements:** A folder of raw TDT recording tanks that were recorded using the repeating on/off pattern, and a working TDT Synapse installation.

**Step-by-step Execution Guide:**
1. Edit line 11 (`path`) to point to the folder containing the long recordings you want to split into windows.
2. Save the file.
3. Run the script by typing `python TDT_splitWindows.py` in a command window, or run it via your Python editor.
4. Wait for "All subjects complete" to appear — the command window will also print progress for each recording as it finishes.

**Expected Output:** A new `split` subfolder containing a separate, numbered recording folder for each 5-minute window (e.g. `..._0`, `..._1`, `..._2`, etc.), ready to be processed one-by-one in GuPPy.

---

### 4.4 `c_guppy_helpers/createOutput_storeList.py`

**What it does:** GuPPy needs a small settings file called `storesList.csv` in every folder it processes, telling it which signal channels to read. When you have dozens of 5-minute recording-window folders from a single 20-hour session, copying this file into every single folder by hand is slow and error-prone. This script automates that copying step, placing the same `storesList.csv` template into every window's output folder in one go.

**Input requirements:** A single template `storesList.csv` file (placed in your home/desktop folder), and a set of already-created recording-window folders (e.g. the output of `TDT_splitWindows.py`) that need this file copied into them.

**Step-by-step Execution Guide:**
1. Place your correctly filled-in `storesList.csv` template file in the folder referenced by line 8 (`home`).
2. Edit line 9 (`path`) to point to the folder that contains all of your recording-window subfolders.
3. Save the file.
4. Run the script by typing `python createOutput_storeList.py` in a command window, or run it via your Python editor.
5. Wait for "Complete" to print.

**Expected Output:** A copy of `storesList.csv` placed inside each recording-window's designated output folder, so that GuPPy can be run on all of them without needing to set this up manually each time.

---

### 4.5 `e_figure_metric_generation/animate_z-score_graph.py`

**What it does:** Once GuPPy has processed a recording and produced a z-score trace (a measure of how strongly your fiber photometry signal rises and falls over time), this script creates an animated video of that trace being drawn on screen, second by second, similar to a heart-rate monitor. This is useful for presentations or for visually inspecting how the signal behaves in real time; particularly when paired with the behavioural video recording associated with the trace.

**Input requirements:** A folder containing GuPPy's output files for one recording, specifically `timeCorrection_m.hdf5` and `z_score_m.hdf5`.

**Step-by-step Execution Guide:**
1. Edit line 12 (`folder`) to point to the GuPPy output folder for your recording.
2. Edit line 13 (`subject`) to a short name/ID for your animal (used for naming output files).
3. Make sure `ffmpeg` (free video-encoding software) is installed on your computer, as this script needs it to save the video.
4. Save the file, then run it by typing `python animate_z-score_graph.py`, or run it via your Python editor.
5. A graph window will pop up while the animation is being built — this is normal and can be closed once the video has finished saving.

**Expected Output:** A CSV file (`<subject>_z-score_bin.csv`) containing the z-score data averaged into 1-second steps, and a video file (`_z-score_ani.mp4`) showing the trace animate over roughly 5 minutes of recording.

---

### 4.6 `e_figure_metric_generation/extract_meanZ_behaviour.py`

**What it does:** This script answers the question "was the fiber photometry signal higher or lower while the animal was performing a specific behaviour (e.g. eating, drinking), compared to when it wasn't?" It requires that you (or a scoring program) have already created a `stamps.csv` file recording the start and stop time of each behaviour of interest. The script then looks up the z-score signal during each of those time windows, averages it, and also calculates the average signal during all the *remaining* time not covered by a labelled behaviour ("other activity").

**Input requirements:** A main folder containing subfolders (named starting with `week`) for each recording, each of which must contain: a `stamps.csv` file (with `start`, `stop`, and `behaviour` columns) and a GuPPy output folder containing `z_score_m.hdf5`.

**Step-by-step Execution Guide:**
1. Confirm each recording folder has both its `stamps.csv` behaviour file and its GuPPy output folder in place.
2. Edit line 13 (`folder`) to point to the main folder containing all your week/recording subfolders.
3. Save the file, then run it by typing `python extract_meanZ_behaviour.py`, or run it via your Python editor.
4. Progress messages including start/finish time and elapsed minutes will print to the command window.

**Expected Output:** A single `results.csv` file listing, for every recording, the average z-score during each labelled behaviour, plus the average z-score for all remaining ("other") activity.

---

### 4.7 `e_figure_metric_generation/graph_20hour_zScore.py`

**What it does:** This script processes a full week's worth of GuPPy results across a whole group of animals and across different experimental conditions (in this script: `week1_fed`, `week2_fasted`, `week3_hfd` — a high-fat diet condition). For each animal it produces an individual z-score graph, then combines every animal into a single group-average graph with a shaded/dashed marker for a light-cycle change, and finally overlays the fed, fasted, and high-fat-diet group averages on top of one another for direct comparison.

**Input requirements:** A main folder (matching the structure the author uses, e.g. organised by sensor type and week) containing one subfolder per animal, each with GuPPy's `timeCorrection_m.hdf5` and `z_score_m.hdf5` output files.

**Step-by-step Execution Guide:**
1. Edit line 14 (`home`) to point to your main results folder.
2. Edit lines 15–18 (`week1`, `week2`, `week3`, `sensor`) to match your own folder/condition naming.
3. Save the file, then run it by typing `python graph_20hour_zScore.py`, or run it via your Python editor.
4. Several graph windows will appear one after another as each processing step completes — review and close each one to let the script continue.

**Expected Output:** Individual z-score graphs (`.png`/`.svg`) for each animal, a combined spreadsheet of all animals' binned data per condition, mean and standard-deviation z-score spreadsheets, an averaged z-score graph per condition, and a final combined comparison graph (`allGroups.png`/`.svg`) overlaying fed, fasted, and high-fat-diet averages.

---

### 4.8 `e_figure_metric_generation/representative_concatinated_zScore.py`

**What it does:** This script produces a single, clean, publication-ready graph showing one animal's entire z-score trace across a whole recording session, with the x-axis labelled in Zeitgeber Time (ZT hours — a standard way of describing time relative to the light/dark cycle rather than the clock). It's typically used to create a "representative example" figure for a paper or presentation, rather than for statistical analysis.

**Input requirements:** A single GuPPy output folder for one animal/recording, containing `timeCorrection_m.hdf5` and `z_score_m.hdf5`.

**Step-by-step Execution Guide:**
1. Edit line 13 (`folder`) to point to the GuPPy output folder for the recording you want to showcase.
2. Optionally adjust line 14 (`fontsize`) or line 15 (`color`) to change how the graph looks.
3. Save the file, then run it by typing `python representative_concatinated_zScore.py`, or run it via your Python editor.
4. A graph window will appear — review it, then close it to finish.

**Expected Output:** A vector graphic file, `concatenated_z-score.svg`, showing the full z-score trace labelled by time of day, suitable for use in a figure or publication.

---

### 4.9 `f_video_processing_analysis/ffmpeg_splitVideos.py`

**What it does:** If you filmed an animal continuously throughout a 20-hour, on/off-style fiber photometry session, this script cuts that single long video into the matching 5-minute clips, in sync with the recording windows used for the photometry data. This keeps your video and photometry data organised in the same window-by-window structure, which makes it much easier to line up behaviour with signal later.

**Input requirements:** One or more continuous video recording files, and a working installation of **ffmpeg** (free video-processing software) on your computer.

**Step-by-step Execution Guide:**
1. Edit line 10 (`mouse`) and line 11 (`week`) to identify this recording session.
2. Edit line 12 (`home`) to point to the main folder containing your video files (the script expects them inside a `week`/`mouse` subfolder structure).
3. Save the file, then run it by typing `python ffmpeg_splitVideos.py` in a command window.
4. The command window will print each file name as it's processed, followed by "All subjects complete" when finished.

**Expected Output:** A `split` subfolder containing one short `.avi` video clip per 5-minute recording window, named using the mouse ID, week, and window number.

---

### 4.10 `f_video_processing_analysis/Video_reduce_fps.py`

**What it does:** Behavioural videos are often recorded at a high frame rate (e.g. 30 frames per second), which produces very large files and can slow down downstream tracking software. This script reduces a video down to just 1 frame per second, which is often all that's needed for slower behaviours (such as general activity/movement tracking) and dramatically reduces file size and processing time for DeepLabCut/SIMBA.

**Input requirements:** One or more video files in a single folder, and a working installation of **ffmpeg**.

**Step-by-step Execution Guide:**
1. Edit line 9 (`path`) to point to the folder containing the videos you want to convert.
2. Save the file, then run it by typing `python Video_reduce_fps.py` in a command window.
3. The command window will print each command as it runs, followed by "All subjects complete" when done.

**Expected Output:** A new copy of each video, saved in the same folder with `_fps-1.avi` added to its name, at the reduced 1-frame-per-second rate.

> **Note:** Only use the reduced-frame-rate video for behaviours that unfold slowly. Fast or brief behaviours may be missed entirely at 1 frame per second.

---

### 4.11 `f_video_processing_analysis/SIMBA_extract_kinematics.py`

**What it does:** After you've tracked an animal's body position with DeepLabCut and processed it through SIMBA, SIMBA exports a spreadsheet of body-part coordinates for every video frame. This script reads those coordinate spreadsheets and calculates a simple measure of overall movement: how far the animal's torso mid-point moved between one frame and the next. Frames where the tracking wasn't confident (a low "probability" score) are excluded so that tracking glitches don't get counted as real movement.

**Input requirements:** A folder of SIMBA's `features_extracted` CSV files, each of which must contain `torsomid_x`, `torsomid_y`, and `torsomid_p` (the tracking confidence score) columns.

**Step-by-step Execution Guide:**
1. Edit line 9 (`path`) to point to your SIMBA project's `features_extracted` folder.
2. If needed, adjust line 11 (`pixel_distance`) — this is a conversion factor used to turn pixel measurements into a real-world distance unit; ask whoever set up your camera/arena for the correct value.
3. Save the file, then run it by typing `python SIMBA_extract_kinematics.py` in a command window, or run it via your Python editor.
4. The command window will print each file as it's loaded, followed by the total time taken.

**Expected Output:** A single spreadsheet, `torsomidMovement_ALL.csv`, containing one column per input recording, listing the frame-by-frame movement distance of the animal's torso throughout that recording.
