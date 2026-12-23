# <u>PROJECT: AEGIS</u>

### Overview: 
Building an autonomous 2WD SLAM robot for personal exploration of engineering sectors; Arkwright Scholarship; Big Bang Competition  

**A.E.G.I.S** - **A**utonomous **E**xploration for **G**round **I**ntelligence and **S**afety - Named after the great shield from Greek Mythology owned by Zeus and is the ultimate symbol of protection.

---

### <u>The Problem: Risky Indoor / Outdoor Reconnaissance</u>
In urban defence, search-and-rescue and disaster response situations, entering unknown or heavily damaged buildings carries an extreme human risk. While military-grade UGVs exist, their high cost (£10,000–£50,000+) makes them too expensive to risk in high-attrition scenarios. Furthermore, heavy smoke or dust can render optical cameras and LiDAR units redundant due to light scattering.

### <u>Case Studies: Grenfell Tower & Fukushima Nuclear Accident</u>
During complex indoor structure fires (such as Grenfell Tower, 2017) and urban disasters (Fukushima Nuclear Accident, 2011) search-and-rescue teams risk more humans by sending their own in. Depending on the gravity of the situation - or once people have been evacuated - the UGV can be deployed to further investigate the state of the accidents.

This project explores this UGV by utilizing low-cost acoustic sonar on an expendable £39.12 platform to map compromised positions where optical vision fails.

### <u>The Solution: Expendable Sonar UGV</u>
This project explores this UGV by utilizing low-cost (£39.12) acoustic sonar on an autonomous 2WD chassis to map compromised positions where optical vision fails:

* **Low Risk / High Reward:** At under £50, if the robot gets damaged or lost in a high-risk area, it’s not a major financial loss compared to a £10k military UGV and it is easily replaceable.
* **Environmental Resilience:** Acoustic ultrasonic pulses penetrate heavy smoke and dark environments that obscure visual LiDAR and camera sensors.

---

## <u>Target Bill of Materials (BOM) & Budget</u>
* Arduino Uno R3 Kit **(~£23)**
* ESP32 **(FREE - utilised AliExpress deal)**
* ESP32 Expansion Board (FEMALE HEADERS + SCREW TERMINALS) - **(FREE - AliExpress)**

* Wires (U-Shaped + M-F Pack) - **(£2.35)**

* 4x AA Enclosed Battery Holder with switch **(£1.95)**
* HC-SR04 Sonar + SG90 Servo **(£2.78)**
* 2x HC-020K Speed Sensors / Encoders **(£2.07)**
* TB6612FNG Motor Driver **(£1.88)**
* 2x Pre-soldered TT Motors **(£1.11)**
  
* Starter 2WD Commercial Chassis  -- testing hardware and identifying flaws when using pre-made templates **(£3.98)**

---

* **Target Budget: ~£50.00**
* **Equivalent 2D LiDAR Platform (Estimated):** **~£160.00 – £200.00**

* **TRUE COST: £39.12** 

---

## <u>4-Term Roadmap Schedule</u>

* **[x] Term 1 (Y10): Phase 1 — Pygame Simulation Sandbox (Pure Math & 2D Kinematics)**
  * Build 2D software environment to develop understanding of robot kinematics and sonar raycasting math. Also develop simple logic for automation. 
* **[x] Term 2 (Y10): Phase 2 — 3D Physics & Circuit Simulation (Webots + ROS2, Circuit Schematics and Validation - Wokwi, KiCAD)**
  * Simulate the robot within Webots and ROS2 accounting for sensor noise, physics, etc. Use Wokwi to virtually validate circuit. Use a circuit schematic builder e.g KiCAD to remove all guesswork in phase 3.
* **[ ] Term 3/4 (Y10/Y11): Phase 3 — Hardware Fabrication & Wireless SLAM**
  * Assembly of robot on pre-made chassis and implementation of software

---

## <u>Key Milestones</u>

<details>
<summary>PRESS TO SEE FULL LOG</summary>

* **[11/09/26]:** Created repo structure, familiarised myself with Github workflow, and set up development environment. I found it really cool how you can commit straight from VS Code into Github and it saves a lot of time!

* **[12/09/26]:** Created notes.md for raw notes and progression, also started pygame in main_manual.py. Looked briefly over the basic kinematics and math of how the robot works

* **[13/09/26]:** Worked mainly on my iPad, I couldnt understand the math for how to simulate raycasting in python so i worked backwards and managed to prove it! I learnt the formula for the total ray angle and the trig behind raycasting. Honestly it's extremely simple maths it's just the actual concept of what's happening took like 2-3 hours! Also found out apparently this is A-level maths and Uni-level concepts.

* **[27/09/26]:** Had 15 minutes to work on main_manual.py, created and understood math for how to calculate the sonar beams' start angle and the angle distance between the 15 rays.

* **[06/10/26]:** Worked for about an hour or two, finalised first draft of main_manual.py and went through all the formulas / math again 

* **[24/10/26]:** Completed main_automatic.py, ran into some bugs but fixed them eventually. Planning on moving to v3 which will include OOP to simulate the ROS2 architecture. \
\
Updated README project description to add in case studies, and updated some of the BOM. Still wondering what I need to purchase in the future, but I'm trying to utilise the AliExpress welcome deals as much as possible. \
\
Also did more research on how Arkwright Assessors look at projects and how they grade them, gave me insight on what i should implement in my own project to secure as many marks as possible

* **[27/10/26]:** Finished v2_automatic and added random blurs to simulate sensor noise. Also renamed the python files to make them more readable. Started on v3 which is the final part of phase 1. v3 utilises object oriented programming which ultimately helps with the ROS2 workflow. Also created a separate folder for the OOP files.

* **[29/10/26]:** Finished Phase 1 (2 months early!), updated BOM and did lots of research on next steps, i.e how does ROS2 work, what softwares are the best for circuit schematics and testing, what robot chassis I should get etc. Might start working on Phase 2 in the meantime.

* **[07/11/26]:** Revised Phase 1 by adding fuzziness to the GUI, fixed sensor noise. Bought the rest of the components for the robot and finished BOM. Downloaded Linux and I might start on the webots + ROS2 downloads. If not, I'll start the schematics on KiCAD and start validating circuitry. Might have to watch some videos on circuits and robots first though. 

* **[8/11/26]:** Downloaded Linux Ubuntu, Webots and ROS2, but haven't linked it to github / repo yet. Very difficult as I drowned in linux commands but eventually got the hang of the ones you always meed.

* **[14/11/26]:** Main robot kit arrived including chassis, sensor + servo, encoder modules, wires etc. Assembled first part of chassis and found several flaws i.e battery holder doesn't fit properly and motor wires too hard to attatch. \
\
FIX: Purchase an enclosed battery holder to allow more space on top, purchase pre-soldered motors for efficiency.  

* **[15/11/26]:** Formed the servo and sensor turret, and created a radar simulation to test hardware using open-source code found on youtube. (SEE ASSETS FOR PROOF)

* **[16/11/26]:** Finally initialised ROS2 workspace into phase2_webots and created other necessary files. Fixed .gitignore and organised README

* **[27/11/26]:** Tinkered with the UNO R3, created some circuits to fully understand circuitry and how electricity flows

* **[29/11/26]:** ESP32 Expansion board, enclosed battery box, DC Motors arrived. (FINAL PARTS). Created worlds objects such as arena, obstacle and robot

*  **[30/11/26]:** Created ipad drawings for how ROS2 architecture works, started work on reactive_navigator.py to start the brain working. So far working on logic similar to that of phase1_automatic - simple obstacle avoidance.  
 Also created esp32 project to explore SoftAP capabilities, for future manual override using my phone as remote control (SEE ASSETS)

* **[30/11/26]:** Researched and spent time understanding ROS2 Architecture, created a 'cheat sheet' to show the main principles (SEE ASSETS)

* **[7/12/26]:** FIX: Had to rearrange DC Motors since there was a problem - took very long and was very hard - to ensure the pre-soldered were double shafted. (SEE ASSETS)

* **[21/12/26]:** Migrated from powershell / terminal -> vscode for efficiency and readable GUI. Also fixed workflow through symlink  

* **[22/12/26]:** Fixed reactive_navigator and managed to have whole ROS2 architecture working. Very difficult

</details>