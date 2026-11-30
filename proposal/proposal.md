# Project Proposal — Radar over WiFi

**Department of Computer Science**

**CPSC 490 Undergraduate Seminar in Computer Science — Proposal for Capstone Project**

**Group G19 — Titan Security** · Sponsor: RTX-2  
Authors: Do, Jonathan (23jdo5), Cao, Delvin (sopper75), Headley, Zachary (Zwach), Le, Alex (dappurs), Sisavath, Chase (Badtzi)  
Repository: https://github.com/sopper75/CPSC490-G19-TitanSecurity  
Semester: Fall 2026  
Original proposal date: October 4, 2026  
Draft revision date: Nov 29, 2026  


**Draft status:** Sections 0–2 combine the team's supplied project description with revised wording and proposed objectives. Section 4 now includes the planned Wi-Fi CSI data-flow diagrams and associated design-document references. Sections 3 and 5–7, along with the remaining environment and architecture details in Section 4, still require team completion. The team must review the draft, resolve **TO CONFIRM** fields, add actual issue links, and verify references before submission.

## 0. Abstract

In the present day, cheap and inexpensive drones are widely accessible to the average consumer, increasingly being used to disrupt critical infrastructure, or even pose a potential threat to the public. Early detection of these drones is a critical need as the time between detection and impact can determine how well protected people are from potential drone attacks.  

The problem lies within Radar being the obvious solution, but it has a high cost to implement, especially in the case of detecting relatively small objects such as drones which have small radar signatures.  

Our proposal for a solution involves Wi-Fi. Wi-Fi infrastructure is already widespread within homes, campuses, and venues. Using Wi-Fi signals, one can potentially passively detect drones which create a disturbance in the radio waves being emitted. This disturbance can be picked up by analyzing the Channel State Information [1], allowing detection and even estimation of position and movement without the need to implement or install expensive Radar equipment [2].  

This solution is significant, because it potentially resolves a problem using inexpensive yet effective infrastructure. Wi-Fi signals are low energy, short range, yet highly sensitive to reflectance, interference, and background noise, which allows for detection in the first place.  

The goal of this project is to build a prototype which is effective at detecting small drones or signatures representing drones through Wi-Fi signal waves, with evaluations to it’s accuracy, effective range, and rate of false detections. The expected outcome is an assessment of how useful Wi-Fi sensing at an effective cost could provide useful information far ahead of time to those who need it. The reset of the proposal details our methodology, system design, and evaluation plan. 

## 1. Introduction

Radar detects objects by transmitting radio waves and analyzing reflected signals. Wi-Fi also uses radio waves, primarily to exchange data between devices. Signals can reach a receiver along multiple paths after reflecting from surrounding objects. Movement can change these paths and the measured wireless channel. CSI provides measurements that researchers can use to investigate these changes [1].  

Radar over WiFi will examine whether accessible Wi-Fi equipment can provide useful information about nearby drone activity. A central challenge is distinguishing drone-related changes from changes caused by people, interference, or ordinary background variation. Detecting motion alone would not satisfy the project's drone-detection objective.  

The project is motivated by affordability, portability, and setup effort. These benefits will be evaluated rather than assumed. The initial scope is a controlled experimental prototype; results will describe the equipment, environments, and conditions actually tested. They will not establish suitability for operational security or field deployment.  

### 1.1 Related Work

Halperin et al. describe a tool for collecting CSI, providing a foundation for experimental wireless-channel measurements [1]. Geng's thesis and the related DensePose From WiFi paper investigate estimating human pose from Wi-Fi measurements [2], [3]. These works motivate the use of wireless measurements for sensing, but their human-sensing results do not establish drone-detection performance.  

The team's supplied literature review also identifies BFId, which investigates identity inference using Wi-Fi beamforming feedback [4]. Its relevance is that wireless measurements may reveal information beyond their original communication purpose. It addresses a different measurement source and task from the proposed drone classifier. The ESP-CSI project provides a practical example of human-presence sensing with ESP32 equipment [5]. As a project account, it offers implementation context rather than direct evidence of performance for this project's target.  

| Existing approach | Contribution relevant to this project | Strength | Limitation for our project | How Radar over WiFi differs |
|---|---|---|---|---|
| CSI collection tool [1] | Collection of wireless-channel measurements | Provides a basis for reproducible measurement work | Collection alone does not identify drones; equipment compatibility must be checked | Adds labeled drone experiments and detection evaluation |
| Human-pose estimation [2], [3] | Learning relationships between Wi-Fi measurements and physical activity | Investigates richer outputs than presence alone | Human-pose results do not demonstrate drone sensing or transfer to our equipment | Evaluates drone presence and investigates position and movement |
| BFId [4] | Identity inference from beamforming feedback | Highlights information exposed by wireless measurements | Uses a different task and measurement approach | Focuses on drone-versus-non-drone conditions |
| ESP-CSI presence project [5] | Practical sensing with accessible hardware | Offers prototype and deployment context | Human-presence results are not drone-detection results | Measures drone detection, confounding conditions, and range |

These approaches differ in their measurements, targets, and outputs. The proposed contribution is not that Wi-Fi sensing is new, but that the team will evaluate a specific accessible setup for drone sensing and document its practical limitations. Hardware selection and testing must establish which lessons transfer to this project.

**TO CONFIRM:** Team members must verify the comparison against the sources they have read. Select and cite the conventional radar systems used for the later cost and deployment comparison; none have been identified yet.

### 1.2 Problem Statements

**P1. Reproducible measurements:** The project needs a repeatable way to obtain and preserve usable wireless-channel measurements so experiments can be compared and checked.

**P2. Target discrimination and estimation:** Changes in wireless measurements are not unique to drones. It remains uncertain whether the selected equipment can distinguish drone activity from human movement and interference and support useful estimates of position and movement.

**P3. Performance and practicality:** The detection range, error rates, cost, portability, and setup effort of the proposed system have not been established. Without these measurements, its usefulness and trade-offs relative to conventional radar cannot be assessed.

| Problem | Addressed by |
|---|---|
| P1 | Goal 1; Objectives 1.1–1.2 |
| P2 | Goal 2; Objectives 2.1–2.3 |
| P3 | Goal 3; Objectives 3.1–3.3 |

## 2. Goals and Objectives

### Goal 1: Build a Wi-Fi CSI sensing platform

**[[epic:#2]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/2).**

**Objective 1.1: Set up a Wi-Fi transmitter and receiver pair and demonstrate CSI frame capture.**  
Document the equipment and configuration needed to reproduce the setup, and verify that the receiver captures CSI frames during a test recording. **[[story:#8]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/8).**

**Objective 1.2: Save CSI measurements to timestamped files and verify their data quality.**  
Implement a recording process and check the saved measurements for missing or malformed records and timestamp consistency. Document the checks and their results. **[[story:#13]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/13).**

### Goal 2: Detect drones and estimate their position and movement using Wi-Fi CSI

**[[epic:#3]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/3).**

**Objective 2.1: Collect labeled CSI datasets for drone activity, empty background, human movement, and interference conditions.**  
Record the condition and equipment arrangement for each recording. Document the amount of data collected for each condition and separate training and evaluation recordings. **[[story:#14]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/14).**

**Objective 2.2: Train and evaluate a classifier that distinguishes drone presence from non-drone conditions.**  
Use the labeled datasets to develop the classifier and evaluate it on recordings excluded from training. Report its predictions for drone activity, empty background, human movement, and interference conditions. **[[story:#15]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/15).**

**Objective 2.3: Implement and evaluate estimates of drone position and movement in a controlled test area.**  
Compare the estimates with recorded reference positions and movements. Report position error and how consistently the system identifies movement, including conditions where estimation fails. **[[story:#7]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/7).**

### Goal 3: Evaluate detection performance and practical trade-offs against conventional radar

**[[epic:#4]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/4).**

**Objective 3.1: Measure drone-detection accuracy, missed detections, and false detections on held-out test recordings.**  
Report the evaluation results and define how each metric is calculated. Present results separately for the tested conditions so that the effects of human movement and interference are visible. **[[story:#6]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/6).**

**Objective 3.2: Measure drone-detection performance at multiple distances to determine the effective detection range.**  
Define the distance reference, test arrangement, and criterion for successful detection before conducting the evaluation. Repeat trials at each tested distance and report the farthest tested distance that meets the criterion under those conditions. **[[story:#16]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/16).**

**Objective 3.3: Compare prototype cost, portability, and setup effort with selected conventional radar systems using documented evidence.**  
Record the prototype's equipment cost, physical size, weight, and setup time. Compare these measurements with available published information for the selected radar systems, identifying unavailable data and differences in capabilities or testing conditions. **[[story:#17]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/17).**

The proposed radar comparison is literature-based rather than a commitment to obtain radar equipment. The team must confirm this scope. Performance thresholds, trial counts, and test distances will be specified before final evaluation. Surrogate targets, if used during development, will be identified separately and will not be presented as evidence of actual drone detection.

### Goal 4: Maintain clear team organization and documentation [[epic: #55]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/55)

**Objective 4.1: Define and document team roles and leadership designation.**  
Record each team member's role and the designated team leader in the project README. **[[story:#56]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/56).**

**Objective 4.2: Define different approaches considered and choosen approach.**
Define the approaches considered for achieving the stated goals, listing possible strategies and reasoning that decided between them. **[[story:#67]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/67).**

**Objective 4.3: Complete Sprint 2 Review.**  
Complete the Sprint 2 review in `docs/sprint-reviews/sprint-2.md`, recording progress, velocity, carry-overs, and member contributions for Sprint 2. **[[story:#69]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/69).**

**Objective 4.4: Release the end-of-Sprint-2 build to main.**  
Merge the reviewed Sprint 2 work from develop into main through a release branch and tag it v0.2, so main holds the work submitted for the sprint. **[[story:#73]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/73).**

**Objective 4.5: Add documentation for project proposal for enviornment**
Write §4 environment of the Titan Security project proposal, describing the operating and testing environment, three per-epic specification summaries and a design narrative. **[[story:#97]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/97).**


## 3. Proposed Approaches

Our approach consists of mounting Wifi antennas to tripods, connected to a mini microcontroller detecting CSI packets, and sending the packets received to two computers. These two computers jobs are to filter the packets for any traffic that is not needed. The computers will then send the filtered packets to a main processing computer, which then processes the CSI packets to detect for drone movement & detection.

We considered two alternatives. One was to have only computer filter the CSI packets to be sent for processing. This streamlines the process, and makes the test setup easier to configure. But this creates a single bottleneck, meaning if the packet rate increases, or all the antennas start sending traffic, could slow down the filtering or worse, shut down the pipeline if the computer is overwhelmed. Another was to use standard Wifi adapters to intercept traffic instead of the microcontrollers. These are more familar and more widely available, but usually it's signifcantly harder to capture CSI packets without specailized hardware, making it harder to configure the setup.

We chose two filtering computers feeding one processing computer, using the microcontroller modules, because this keeps each stage's workload manageable and gives us direct access to CSI. Exact implementation is described in §4.

## 4. Required Environment, Resources, and Planned Activities

### 4.1 Environment and resources

For the November indoor trial, we placed four Seeed Studio XIAO ESP32-S3 receivers with external antennas on tripods around the test area. Each board sent pings to a GL.iNet GL-MT3000 router over 2.4 GHz Wi-Fi and recorded channel state information (CSI) from incoming Wi-Fi frames. CSI describes how the signal reaches a receiver at different frequencies. We used a movable metal reflector to compare the readings during stillness, walking, reflector movement, and walking with the reflector.

Two MacBooks each recorded data from two receivers through a USB hub. Each MacBook saved the raw readings locally so we could reanalyze the trial afterward. It also sent a summary over an Ethernet switch to a third MacBook, which displayed one live graph per receiver. The switch connected the three computers. The router provided the wireless link to the receivers and was separate from that wired network.

We built the receiver firmware in C with ESP-IDF 6.0.3 using Espressif's ESP-CSI router example. We first tested a single receiver on Windows 11 before running the four-receiver setup on macOS. On the recording laptops, Python and pyserial read the USB data. For offline analysis, we used NumPy to calculate how much the signal amplitude varied and Matplotlib to plot those changes over time. The November graphs used these calculations directly; machine learning remains a later stage of the project. [task:#86](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/86)

#### Testing environment

Testing takes place in a controlled area chosen so that the conditions of each session can be documented and repeated. The November indoor trial established the baseline arrangement. Four receivers stood on tripods around the test area, and the router was at a fixed position. A movable metal reflector stood in for a drone. The trial compared four conditions: stillness, a person walking, the reflector moving, and a person walking while the reflector moved. Reflector recordings are labeled as surrogate trials and kept separate from drone trials.

Later sessions will add flights with an actual drone and extend the conditions to the four classes defined in the Drone Detection specification: drone activity, empty background, human movement, and wireless interference. For the effective-range tests under Objective 3.2, the team plans to mount the receivers at roughly 1.2 to 1.5 m and measure distance as the horizontal ground distance from the center of the receiver array to the target. The tested distances, the number of trials at each distance, and the success criterion will be fixed before any range trial is run, so that the results cannot shape the criteria used to judge them.

#### Environmental conditions and setup considerations

Because CSI reflects every path the signal takes from transmitter to receiver, anything that changes those paths changes the measurement. Indoors, walls, floors, furniture, and equipment create multipath reflections, so the same target can produce different readings in different rooms or at different positions within one room. A person is a larger and more reflective target than a small drone, which makes human movement both a likely source of false detections and an explicit test condition. The 2.4 GHz band is shared with campus Wi-Fi networks, Bluetooth devices, and other equipment, whose traffic can add noise to the channel. The team therefore records the channel used in each session and filters out frames that did not come from the test devices.

Antenna height, orientation, and spacing all affect signal strength, as do the distance between transmitter and receivers and whether the path between them is line-of-sight. For that reason, the equipment arrangement is recorded with every session and held constant within any set of trials that will be compared. Because two separate computers record the receivers, their clocks need to be aligned before recordings from different receivers can be combined. Outdoor sessions add wind, temperature changes, and nearby moving vehicles or vegetation as further sources of variation, and these will be noted with each recording. To control for these effects, the team plans to begin each session with a recording of the empty area as its baseline, and to store the condition label, session identifier, equipment arrangement, and channel alongside every timestamped recording. [task:#99](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/99)

### 4.2 How data moves through the system

The Titan Security prototype is a pipeline. A signal enters at one end, is turned into stored and checked measurements in the middle, and leaves as datasets and quality reports that the drone-detection stage can consume. This section walks through that pipeline in order, from the first radio transmission to the last validated file, and explains why each stage is separate from the others.

**The signal source and the environment.** Everything starts with a GL.iNet GL-MT3000 router acting as the transmitter. It stays at a fixed position and provides the Wi-Fi link that the receivers listen to. The signal travels through the test area, where walls, furniture, people, and any object in the space reflect it along multiple paths. When something in the area moves, those paths change, and so does the signal that arrives at each receiver. This is the effect the project measures. It also means the environment is an input to the system, not just a backdrop. Interference from other 2.4 GHz devices and the movement of people both enter the data, and the system must be built to tolerate them and record them.

**Capturing the measurements.** Four Seeed Studio XIAO ESP32-S3 boards, each with an external antenna on a tripod, serve as receivers. Each board pings the router and records channel state information (CSI) from the frames it receives. CSI describes how the signal arrived at the receiver across different frequencies, which is more detailed than a single signal-strength number. The firmware is written in C with ESP-IDF, based on Espressif's ESP-CSI router example. Each board streams its readings over USB to a recording computer.

**Recording and tagging.** Two MacBooks each connect to two receivers through a USB hub. A Python program using pyserial reads the incoming readings and saves them locally in raw form. Keeping the raw data untouched is a deliberate choice: it lets the team reanalyze a trial later with different methods without repeating the experiment. Each reading receives a timestamp as it is recorded, and each recording is stored with its metadata: the condition label, session identifier, equipment arrangement, and Wi-Fi channel. Because two separate computers record different receivers, their clocks must be aligned before their data can be combined. This is a known weakness of the design, and the validation stage checks for it.

**Live monitoring.** While recording, each MacBook also sends a summary of its data over an Ethernet switch to a third MacBook. That machine displays one live graph per receiver, so the operator can see during a trial whether each receiver is working. The wired network is separate from the router's wireless link, so monitoring traffic never competes with the signal being measured.

**Validation.** After recording, the data passes through a quality check. The check looks for missing or malformed records and for inconsistent timestamps. Data that passes becomes a validated dataset. A quality report describes what was found, including any records that failed. Separating raw recordings, validated datasets, and reports means a problem found late can always be traced back to the original data.

**Hand-off to detection.** The validated datasets are the only input the drone-detection stage receives. Detection itself is outside this subsection. Keeping a clear boundary here means the sensing platform can be tested and trusted before any classifier depends on it.

**Current status.** The November indoor trial demonstrated the capture, recording, and live display stages. Those graphs used NumPy to calculate signal amplitude variation and Matplotlib to plot it over time. Automated validation and full timestamped recording across all four receivers are planned work under Objectives 1.1 and 1.2, not completed functionality.

*Supporting issues: [#8](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/8), [#13](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/13), [#45](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/45), [#47](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/47), [#65](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/65).*

### 4.3 Diagrams

![Level 0 CSI data flow showing the transmitter, test environment, sensing system, experiment operator, and drone detection pipeline](../docs/design/diagrams/csi-dfd-level0.png)

**Figure 1. Level 0 Wi-Fi CSI data flow.** The sensing system as a single process, with its external inputs and outputs.

![Level 1 CSI data flow showing measurement capture, timestamping, raw storage, validation, and output datasets](../docs/design/diagrams/csi-dfd-level1.png)

**Figure 2. Level 1 Wi-Fi CSI data flow.** The sensing system split into capture, timestamping, raw storage, and validation.

![High-level architecture of the Titan Security system](../docs/design/diagrams/high-level-architecture.png)

**Figure 3. High-level architecture.** The transmitter, receivers, recording computers, and downstream detection and evaluation components.

![System context diagram showing the system boundary and external components](../docs/design/diagrams/system-context.png)

**Figure 4. System context.** The system boundary, with the transmitter, receivers, recording computers, and operator.

![Sequence diagram of the data collection process](../docs/design/diagrams/sequence-diagram.png)

**Figure 5. Data collection sequence.** The order of interactions from transmission to stored recordings.

#### 4.4 Design narrative

Figure 1 shows the sensing system as a single process, with everything that crosses its boundary drawn as an arrow. It deliberately says nothing about what happens inside the system. The purpose is to settle what goes in and what comes out before any internal detail is added. Every later figure can then be checked against these same inputs and outputs. Reading the figure from left to right, the Wi-Fi transmitter sends signals through the test environment, and the sensing system receives what arrives. The experiment operator and the drone detection pipeline sit on the right, as the two parties that receive the system's outputs. This keeps the scope of the project easy to state at a glance.

The signal enters first. The GL.iNet GL-MT3000 router acts as the transmitter at a fixed position, so its placement remains consistent from one session to the next. The signal crosses the test environment, where walls, furniture, people, and other objects reflect it along multiple paths. What reaches the receivers is affected by these reflections and changes in the environment. The sensing system uses Channel State Information (CSI) to measure how the wireless signal behaves as it travels between the transmitter and receivers. CSI provides information about the signal across different frequencies, allowing the project to examine changes that may be caused by movement or objects in the environment. The operator also sends capture settings and session information into the system. The session information records the condition being tested and the equipment arrangement. Both are stored with each recording because they cannot be reconstructed reliably afterward.

Two things leave the system and go back to the experiment operator. The recording files hold the measurements with their timestamps and session information. The quality reports indicate whether those recordings are usable and list any records that failed a check. A third arrow, drawn dotted, carries validated recordings to the drone detection pipeline, and it is marked planned because that pipeline does not exist yet. In the November trial, the router supplied the signal, the four receivers measured it, and the operator viewed live graphs and kept raw recordings. The arrow to the detection pipeline was not used in that trial, because classification remains a later stage. The project is responsible for capture, recording, and validation, while the router, the room, and the people in it supply signals and disturbances but are not parts of the system. [issue #47]

Figure 2 opens the single process in Figure 1 into three smaller processes and three data stores, and it reads from top to bottom in the order a measurement is handled. The processes are numbered 1.0, 2.0, and 3.0, and the stores are labeled D1, D2, and D3. Everything starts at the wireless test environment, which supplies the received Wi-Fi signals that enter process 1.0. Those signals are what the router transmitted after the room, the people, and any other object have changed them. Process 1.0 captures the CSI measurements from the signals, using the capture settings that the experiment operator supplies. In the November trial, this step was done by four Seeed Studio XIAO ESP32-S3 receivers, each extracting CSI from the frames it received over 2.4 GHz Wi-Fi. Each receiver streamed its readings over USB to a MacBook, which read them with Python and pyserial. The capture settings come from the operator because the same hardware can be configured in different ways, and a recording is only useful if the settings are known. The output of this process is a stream of CSI measurements that passes to process 2.0.

Process 2.0 adds timestamps and metadata to each CSI measurement. The timestamps come from the recording computer, and the metadata comes from the experiment information that the operator provides. That information includes the session identifier, the condition being tested, the equipment arrangement, and the Wi-Fi channel. Both are attached at this stage because they cannot be reconstructed reliably after a session ends. Timestamps need particular care, because two separate computers recorded the receivers in November, so their clocks must be aligned before recordings from different receivers can be combined. The result is a set of timestamped records, which are written to D1, the raw CSI recordings. D1 is never edited after it is written, which keeps the original data available for any later analysis. This was the idea behind the November trial, where each MacBook saved its raw readings locally so the team could analyze the trial again afterward. NumPy then calculated how much the signal amplitude varied, and Matplotlib plotted those variations over time.

Process 3.0 validates the data quality by reading the recorded measurements from D1. It checks each recording for missing or malformed records and for inconsistent timestamps. The output is split in two. Records that pass go to D2, the validated CSI dataset, as accepted records, and the findings go to D3, the quality reports, as validation results. D3 sends a quality report back to the experiment operator, so the operator can see whether a session produced usable data. A dotted arrow leaves D2 for the future drone detection pipeline, labeled as future classifier input, because no classifier exists yet. Keeping the three stores separate means a problem found late can always be traced back to the original recording. The November trial covered capture and local recording, so process 1.0 and part of 2.0 were used. Automated validation, the validated dataset, the quality reports, and full timestamped recording across all four receivers are planned work under Objectives 1.1 and 1.2. [issue #47]

Figures 3 through 5 together describe how Titan Security's components interact, following the order in which data moves through the system. As Figure 5 shows, a session begins when the experiment operator configures the router's network, channel, and bandwidth, then starts recording on the capture computers and enters the session's condition and equipment arrangement. The router transmits through the test area, and each ESP32-S3 receiver exchanges traffic with it and extracts CSI from the incoming frames. The drone, people, or objects in the area alter those frames before they arrive.

Each receiver streams its measurements over USB to a capture computer, which reads them with Python and pyserial. Two capture computers each serve two receivers through a USB hub. They save the raw readings locally, so every trial can be reanalyzed, and forward a summary over a wired Ethernet switch to a third computer that displays one live graph per receiver. Sending these summaries over the wired network keeps recording traffic off the wireless channel being measured. A traffic filter then removes baseline traffic and frames from devices outside the test, and the remaining frames are written as timestamped recordings tagged with the session identifier. The validator checks each recording and returns counts of accepted and rejected records to the operator, and accepted recordings enter the validated dataset.

Figure 3 shows the main parts of the system and groups them by what they do, which gives four groups: the test environment, acquisition, processing, and analysis. Where Figures 1 and 2 follow the data, this figure follows the equipment. A reader can use it to see which piece of hardware or software does which job. The test environment holds the things the system is meant to sense, which are a drone, people, and other objects. These are drawn as sources of disturbance and not as parts of the system. The acquisition group holds the equipment that sends and receives the signal. The GL.iNet GL-MT3000 router is the transmitter, and in the November trial it ran on 2.4 GHz.

Four Seeed Studio XIAO ESP32-S3 boards with external antennas on tripods are the receivers. Each board pings the router and extracts CSI from the frames it receives. Two MacBooks serve as capture computers, and each is connected to two receivers through a USB hub. A third MacBook displays one live graph per receiver, and it receives its summaries over a wired Ethernet switch that joins all three computers. The switch is separate from the router's wireless link, so monitoring traffic never competes with the signal being measured. The team uses several inexpensive receivers placed around the area rather than one specialized receiver. This gives the system multiple views of the same disturbance while keeping the cost and weight of the kit low.

The processing group holds the traffic filter, the timestamped recordings, and the validator. The filter removes baseline traffic and frames from devices outside the test, and the remaining frames are written as timestamped recordings tagged with the session identifier. The validator then checks each recording and passes only accepted records on to the validated dataset. The analysis group holds the drone detection pipeline from Epic #3 and the evaluation from Epic #4. Both are drawn as planned, because the classifier will consume labeled, validated recordings and the evaluation will score its predictions against the recorded conditions. The November trial built and ran the acquisition group and the local saving of raw readings, and its analysis used NumPy and Matplotlib on amplitude variation. The filter, the validator, and both analysis stages are not built yet, so each group depends on the one before it and the planned work cannot start until the earlier stages produce trustworthy data. [issue #65]

Figure 4 draws the system boundary around this sensing pipeline. The operator, the transmitter, and the test environment lie outside it and supply settings, signals, and disturbances. The drone detection pipeline sits downstream as a consumer of validated recordings. Within Figure 3, the acquisition and processing stages exist in their current form: the November trial produced live graphs and offline NumPy analysis of amplitude variation. The analysis stages are planned. The classifier developed under Epic #3 will consume labeled, validated recordings, and the evaluation work under Epic #4 will score its predictions against the recorded conditions.

Several design decisions shaped this architecture. The team uses several inexpensive receivers placed around the area rather than one specialized receiver. This gives the system multiple views of the same disturbance while keeping the cost and weight of the kit low. ESP32-S3 boards were chosen as receivers because the ALFA adapters' driver does not expose CSI. The alternatives considered were patched OpenWrt firmware that extracts CSI on the MediaTek-based router, and packet-only sensing through the ALFA adapters in monitor mode. The first adds firmware risk, and the second gives a weaker signal than true CSI. Raw recordings are preserved alongside processed versions so that later changes to filtering or validation can be applied to earlier trials without repeating them. [issue #65]

Figure 5 follows one recording session in time order, which makes it the figure to read first for anyone who has to run a session. The session begins when the experiment operator configures the router's network, channel, and bandwidth, so the signal matches earlier sessions. The operator then starts recording on the capture computers and enters the condition being tested and the equipment arrangement. Entering this information first matters because it is stored with every recording and cannot be reconstructed reliably afterward. Once recording starts, the router transmits through the test area. A drone, a person, or an object in the area changes the frames before they arrive, and that change is what the system is meant to detect. Each ESP32-S3 receiver exchanges traffic with the router and extracts CSI from the incoming frames.

The receivers stream their measurements over USB to the capture computers, which read them with Python and pyserial. The two capture computers each serve two receivers through a USB hub. They save the raw readings locally and forward a summary over the Ethernet switch to the third computer, which displays one live graph per receiver. A traffic filter then removes baseline traffic and frames from devices outside the test. The remaining frames are written as timestamped recordings tagged with the session identifier. When the session ends, the operator asks the validator to check the recording. The validator reads the recording and returns the number of accepted and rejected records to the operator, along with any errors it found.

Only accepted records go forward, which keeps damaged data away from the later analysis. The last two steps send an accepted, labeled recording to the drone detection pipeline. The pipeline returns a drone-presence prediction to the operator. Those steps depend on Epic #3 and are not built yet. The November trial covered the first half of the sequence: configuring the router, transmitting, receiving, recording raw readings, and showing live graphs. Filtering, validation, and detection remain planned. [issue #65] 

### 4.5 Specification and design documents

**Every specification and design document the team writes must be listed here** with the objective it serves. This section acts as the index of the project's technical detail. CI gate G9 checks for links to these documents.

| Document                                                             | Kind          | Covers                                                                                                | Issues                                                                      |
| -------------------------------------------------------------------- | ------------- | ----------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| [Wi-Fi CSI Sensing Specification](../docs/specs/wifi-csi-sensing.md) | specification | Hardware configuration, CSI acquisition, timestamped recording, data quality, and acceptance criteria | [task:#45](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/45) |
| [CSI Data Flow Design](../docs/design/csi-data-flow.md)              | design        | Level 0 and Level 1 CSI data flow; Objectives 1.1–1.2, high level architecture, sequence diagram, system context diagram | [task:#47](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/47) and [task:#65](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/65)|
| [Drone Detection Specification](../docs/specs/drone-detection.md) | specification | Drone detection requirements and acceptance criteria | [task:#49](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/49) |
| [Evaluation Specification](../docs/specs/evaluation.md) | specification | Detection performance and evaluation requirements | [task:#50](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/50) |

| Document | Kind | Covers | Issues |
|---|---|---|---|
| 〈docs/specs/account-management.md〉 | specification | 〈account management requirements〉 | 〈#n, #n〉 |
| 〈docs/design/architecture.md〉 | design | 〈system architecture + data model〉 | 〈#n〉 |

The CSI Data Flow Design documents the proposed sensing subsystem through Level 0 and Level 1 diagrams. It identifies external inputs, measurement capture, timestamping, raw recording storage, validation, and the intended downstream detection pipeline. It also contains a high level architecture diagram showing how all parts of the system is connected, sequence diagram showing the structural view, and context diagram showing the workflow. Its editable Mermaid source and exported images are maintained in `docs/design/`.

The specification was merged through for Wi_Fi Sensing Specification [PR #46](https://github.com/sopper75/CPSC490-G19-TitanSecurity/pull/46), Drone Detection Specification [PR#59] https://github.com/sopper75/CPSC490-G19-TitanSecurity/pull/59. and Evaluation Specification [PR#61]. The design document was developed under [issue #47](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/47) and [issue:#65](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/65)

**Remaining documentation:** The team must add other specifications and design documents to this index as they are completed. The repository's worked examples, `docs/specs/example-spec.md` and `docs/design/example-design.md`, should be handled according to the course repository instructions.

### 4.6 Planned activities — the work items

The goals and objectives are listed in §2 as epics and user stories. The following table links supporting work items.

| Issue | Type | Activity | Parent | Owner | Sprint |
|---|---|---|---|---|---|
| [[task:#11]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/11) | task | Update proposal sections 0–2 | Standalone | 23jdo5 | Sprint 1 |
| [[task:#20]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/20) | task | Clean up proposal header and §2 issue links | Standalone | sopper75 | Sprint 1 |
| [[task:#23]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/23) | task | Update course files to CPSC 490 c155339 | Standalone | sopper75 | Sprint 1 |
| [[task:#26]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/26) | task | Revise §0–§1 from HW#4 feedback | Standalone | sopper75 | Sprint 1 |
| [[task:#27]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/27) | task | Write §1.1 Related Work (comparative table) | Standalone | Zwach | Sprint 1 |
| [[task:#28]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/28) | task | Write §1.2 Problem Statements P1..Pn | Standalone | Zwach | Sprint 1 |
| [[task:#29]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/29) | task | Write §2 Goals and Objectives | Standalone | 23jdo5 | Sprint 1 |
| [[task:#34]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/34) | task | Add #23 and #26-#29 to §4 | Standalone | dappurs | Sprint 1 |
| [[task:#51]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/51) | task | Add Drone Detection (#49) and Evaluation (#50) specifications to proposal §4 | Standalone | dappurs | Sprint 2 |
| [[story:#13]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/13) | user-story | Objective 1.2: Save CSI measurements to timestamped files and verify their data quality | Epic #2 | sopper75 | Sprint 3 |
| [[story:#14]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/14) | user-story | Objective 2.1: Collect labeled CSI datasets for drone activity, empty background, human movement, and interference conditions | Epic #3 | Badtzi | Sprint 3 |
| [[story:#15]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/15) | user-story | Objective 2.2: Train and evaluate a classifier that distinguishes drone presence from non-drone conditions | Epic #3 | 23jdo5 | Sprint 3 |
| [[story:#7]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/7) | user-story | Objective 2.3: Implement and evaluate estimates of drone position and movement in a controlled test area | Epic #3 | dappurs | Sprint 3 |
| [[task:#86]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/86) | task | Write the hardware and software setup in proposal §4 (merged in [PR #87](https://github.com/sopper75/CPSC490-G19-TitanSecurity/pull/87)) | Standalone | 23jdo5 | Sprint 3 |
| [[task:#88]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/88) | task | Write the classifier training and evaluation plan (merged in [PR #89](https://github.com/sopper75/CPSC490-G19-TitanSecurity/pull/89)) | Objective 2.2 | 23jdo5 | Sprint 3 |
| [[pr:#90]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/pull/90) | pull request | Add evaluation report for Objective 3.1 | Objective 3.1 | Badtzi | Sprint 3 |
| [[task:#91]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/91) | task | Add Sprint 3 and 4 work items under Planned Activities | Standalone | sopper75 | Sprint 3 |
| [[story:#6]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/6) | user-story | Objective 3.1: Measure drone-detection accuracy, missed detections, and false detections on held-out test recordings | Epic #4 | dappurs | Sprint 4 |
| [[story:#16]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/16) | user-story | Objective 3.2: Measure drone-detection performance at multiple distances to determine the effective detection range | Epic #4 | Zachary-Headley | Sprint 4 |
| [[story:#17]](https://github.com/sopper75/CPSC490-G19-TitanSecurity/issues/17) | user-story | Objective 3.3: Compare prototype cost, portability, and setup effort with selected conventional radar systems using documented evidence | Epic #4 | 23jdo5 | Sprint 4 |

### 4.7 Remaining work

Sprint 3 builds the data and modeling foundation. Titan Security plans to finish the recording process so CSI measurements are saved to timestamped files and checked for missing or malformed records (Objective 1.2), then use it to collect labeled datasets for drone activity, empty background, human movement, and interference conditions (Objective 2.1). A classifier that separates drone presence from non-drone conditions will be trained and evaluated on recordings held out from training (Objective 2.2). Position and movement estimates will be implemented and compared against recorded reference positions in a controlled test area (Objective 2.3). The hardware and software setup description, the classifier training and evaluation plan, and an evaluation report for Objective 3.1 are merged. The Drone Detection and Evaluation specification text for §4 carries over from Sprint 2.

Sprint 4 turns the Sprint 3 results into the project's evaluation. The team plans to measure detection accuracy, missed detections, and false detections on held-out recordings, reporting results separately for each tested condition (Objective 3.1). Detection will then be repeated at multiple distances against a success criterion defined beforehand, to find the farthest tested distance that meets it (Objective 3.2). Finally, the prototype's cost, portability, and setup effort will be compared with published information for the selected conventional radar systems, noting unavailable data and differences in testing conditions (Objective 3.3). Performance thresholds, trial counts, and test distances will be fixed before final evaluation, and results will describe only the equipment and conditions actually tested.

## 5. Project Outcomes

> Describe the outcomes or deliverables, e.g., final project report, user manuals, source code, data or database files, etc.
>
> Note: the deliverables always include the team GitHub repository, which must already contain prototype v0 (a thin end-to-end proof-of-concept, however small, running when this proposal is submitted). Briefly describe what your v0 demonstrates and how to run it.

〈**One or two paragraphs** explaining the project outcome overall — what will exist when the project is finished, and what it will let someone do. Keep it prose, not a checklist; name the deliverables inside the paragraphs, and say briefly what prototype v0 demonstrates today and how to run it.〉

## 6. Project Timeline

> Identifies tasks (project objectives) to be performed, milestones to be met, and the estimated number of hours for each task.

〈**This is the plan for CPSC 491 next semester** — the implementation timeline, not this semester's proposal work. Identify the tasks (your objectives from §2), the milestones, and the estimated hours for each task, in the order they will be built. State the assumptions it rests on (sponsor availability, data access, hardware).〉

| Task (objective) | Milestone | Owner | Est. hours | Spring phase |
|---|---|---|---|---|
| 〈…〉 | 〈…〉 | 〈…〉 | 〈…〉 | 〈…〉 |
| 〈…〉 | 〈…〉 | 〈…〉 | 〈…〉 | 〈…〉 |

〈Do **not** put this fall's four proposal sprints here — those live on the project board and in `docs/sprint-reviews/`. This section answers "how does the system actually get built next semester?"〉

## 7. AI Usage

> Per the course AI policy (see the syllabus, Use of AI Tools), disclose the AI tools used in preparing this proposal and the prototype: which tools, for what tasks (e.g., code generation, test writing, debugging, diagramming), and approximately what fraction of each artifact was AI-assisted.
>
> Reminder: the prose of this proposal must be your own writing. You remain fully responsible for the correctness of all AI-assisted work, including the prototype code.

〈Your disclosure. Naming the tool is not disclosure — name what it drafted, what fraction of each artifact was AI-assisted, and how you verified it.〉

## 8. References

The following references are retained from the team's supplied draft. Their bibliographic details and support for the statements above require team verification; inclusion here does not certify that they have been independently checked.

[1] Halperin, D., Hu, W., Sheth, A., and Wetherall, D. “Tool Release: Gathering 802.11n Traces with Channel State Information.” *ACM SIGCOMM Computer Communication Review*, 41(1), p. 53, 2011. https://doi.org/10.1145/1925861.1925870

[2] Geng, J. *Dense Human Pose Estimation From WiFi*. Master's thesis, Carnegie Mellon University, Technical Report CMU-RI-TR-22-59, 2022. https://publications.ri.cmu.edu/dense-human-pose-estimation-from-wifi

[3] Geng, J., Huang, D., and De la Torre, F. *DensePose From WiFi*. arXiv:2301.00250. https://arxiv.org/abs/2301.00250. **TO CONFIRM: publication year; the supplied draft lists 2022.**

[4] Todt, J., Morsbach, F., and Strufe, T. “BFId: Identity Inference Attacks Utilizing Beamforming Feedback Information.” *Proceedings of the 2025 ACM SIGSAC Conference on Computer and Communications Security*, pp. 2399–2413, 2025. https://doi.org/10.1145/3719027.3765062

[5] Mengdu. “ESP-CSI: DIY WiFi Human Presence Detection.” *Hackster.io*, January 15, 2026. https://www.hackster.io/limengdu0117/esp-csi-diy-wifi-human-presence-detection-f80508. Accessed October 4, 2026, as recorded in the team's draft.
