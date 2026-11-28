<!-- ASCII portrait next to the animated name -->
<h1 align="center">
  <img src="ascii-portrait.png" height="140" align="middle" alt="ASCII portrait of Shishir" />
  <a href="https://mybroskicicada3301.github.io/ShishirSudeeshNambiar/">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=34&pause=1000&color=E23140&center=true&vCenter=true&width=420&height=60&lines=Shishir+S.+Nambiar;Embedded+%2B+Software;Firmware+%C2%B7+Edge+AI" align="middle" alt="Shishir S. Nambiar" />
  </a>
</h1>

<p align="center"><i>Give in to the pull of a good problem.</i></p>

<p align="center">
  <a href="https://mybroskicicada3301.github.io/ShishirSudeeshNambiar/"><img src="https://img.shields.io/badge/Portfolio-E23140?style=flat-square&logo=githubpages&logoColor=white" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/shishir-s-nambiar/"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <img src="https://img.shields.io/badge/Enschede%2C_NL-555?style=flat-square&logo=googlemaps&logoColor=white" alt="Enschede, Netherlands" />
</p>

<hr>

I'm a third-year Technical Computer Science student at the University of Twente, doing an individual minor in BioRobotics and Cyber-Physical Systems. Most of my work sits where software meets hardware: C firmware for sensor boards, ML models small enough to run on a Raspberry Pi, and the backends that store what they produce.

I joined RoboTeam Twente as a software applicant, got put on embedded, and stayed there. I spent the last year as the only engineer on the rover's sensor board. Outside of code I play basketball and tennis, follow FC Barcelona, and watch more Star Wars and Marvel than I should.

<!-- Experience -->
## Missions logged

| Role | Where | When |
| --- | --- | --- |
| Embedded System Engineer: rover sensor board firmware in C (STM32H7, FreeRTOS, Protobuf) | [RoboTeam Twente](https://github.com/RoboTeamTwente) | Sep 2025 to Jul 2026 |
| AI Intern: n8n workflow that finds a company's competitors with Gemini 2.5 Pro and stores them in PostgreSQL; fixes on aikyro.com | [AI Kyro](https://aikyro.com/finarc) | Jul to Aug 2025 |

<!-- Projects -->
## Campaigns

**Embedded and edge**

- [RoboTeam Twente / ERC-Embedded](https://github.com/RoboTeamTwente/ERC-Embedded): sensor board firmware for the European Rover Challenge rover. It reads flow, pH, pressure and load-cell sensors plus an Xsens IMU. C and PlatformIO on an STM32H7 with FreeRTOS. About 700 hours, all tested on the physical board.
- Ecological AI Threat System (UT, 2026): a Raspberry Pi 5 with a Hailo NPU that spots predators near livestock without sending frames to the cloud. We pruned YOLO11n and quantised it to INT8 (4.26 MB); it runs at about 45 FPS, and background-only training images cut false positives from 14.3% to 6.9%. I did the hardware, the alarm module and the database.
- DAM#21 (UT, 2025): remote monitoring and control for a model dam. Python services on a Raspberry Pi send sensor readings to a Java/Tomcat backend with a web dashboard.

**Solo missions**

- [UpThere](https://github.com/MyBROSKICicada3301/UpThere): a 3D globe showing about 36,000 satellites and debris pieces in real time. SGP4 propagation runs in Web Workers and every object is drawn in one draw call. TypeScript, Three.js, WebGL.
- [FPL-Teamsheet](https://github.com/MyBROSKICicada3301/FPL-Teamsheet): a Fantasy Premier League planner that needs only your team ID. It suggests a 4-point hit only when the numbers justify it and lists the options it turned down. Python standard library and plain JavaScript, no dependencies.
- [Code-Symphony-Compiler](https://github.com/MyBROSKICicada3301/Code-Symphony-Compiler): plays C programs as music. Loops set the rhythm, data types pick the instrument sound, and memory use adds effects. TypeScript.
- [Exegol-Vault](https://github.com/MyBROSKICicada3301/Exegol-Vault): a password manager that keeps entries ("holocrons") in PostgreSQL. The master password is hashed with bcrypt and each entry is encrypted with Fernet.
- [SWISHR](https://github.com/MyBROSKICicada3301/SWISHR): checks basketball shooting form from video with MediaPipe pose estimation and gives voice cues. Vue.js.
- [F1](https://github.com/MyBROSKICicada3301/F1): a Streamlit dashboard for Formula 1 race data, telemetry and driver comparisons, using FastF1.
- [atomic-clock](https://github.com/MyBROSKICicada3301/atomic-clock): a world clock to the millisecond, with a Google Maps location picker and Gemini facts about the place you pick. Vue 3 and Vite on Firebase.

**Alliance contributions**

- [blasf1/MintEDGE](https://github.com/blasf1/MintEDGE/pull/19): the default simulation kept failing because the OpenStreetMap servers were busy. My pull request fetches only roads and adds more fallback servers.
- [RoboTeam Twente website](https://roboteamtwente.nl): moved the team site to a self-hosted platform. I wrote the backend, fixed the slow image loading and set up the content database. Java, PostgreSQL, Nginx, Docker.

<!-- Tech stack -->
## Infinity Stones

<p align="center"><b>Languages</b></p>
<p align="center"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/c/c-original.svg" height="40" alt="C" title="C" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" height="40" alt="Python" title="Python" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/java/java-original.svg" height="40" alt="Java" title="Java" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/typescript/typescript-original.svg" height="40" alt="TypeScript" title="TypeScript" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/javascript/javascript-original.svg" height="40" alt="JavaScript" title="JavaScript" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/html5/html5-original.svg" height="40" alt="HTML5" title="HTML5" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/css3/css3-original.svg" height="40" alt="CSS3" title="CSS3" /></p>

<p align="center"><b>Embedded &amp; edge</b></p>
<p align="center"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/embeddedc/embeddedc-original.svg" height="40" alt="Embedded C" title="Embedded C" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/raspberrypi/raspberrypi-original.svg" height="40" alt="Raspberry Pi" title="Raspberry Pi" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/arduino/arduino-original.svg" height="40" alt="Arduino" title="Arduino" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/opencv/opencv-original.svg" height="40" alt="OpenCV" title="OpenCV" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pytorch/pytorch-original.svg" height="40" alt="PyTorch" title="PyTorch" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/tensorflow/tensorflow-original.svg" height="40" alt="TensorFlow" title="TensorFlow" /></p>
<p align="center"><img src="https://img.shields.io/badge/STM32H7-03234B?style=flat-square&logo=stmicroelectronics&logoColor=white" alt="STM32H7" /> <img src="https://img.shields.io/badge/FreeRTOS-5BA300?style=flat-square" alt="FreeRTOS" /> <img src="https://img.shields.io/badge/PlatformIO-F5822A?style=flat-square&logo=platformio&logoColor=white" alt="PlatformIO" /> <img src="https://img.shields.io/badge/Protobuf-4285F4?style=flat-square&logo=google&logoColor=white" alt="Protobuf" /> <img src="https://img.shields.io/badge/Hailo_NPU-1E1E1E?style=flat-square" alt="Hailo NPU" /> <img src="https://img.shields.io/badge/YOLO11-111F68?style=flat-square" alt="YOLO11" /></p>

<p align="center"><b>Web &amp; backend</b></p>
<p align="center"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/react/react-original.svg" height="40" alt="React" title="React" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/vuejs/vuejs-original.svg" height="40" alt="Vue.js" title="Vue.js" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/threejs/threejs-original.svg" height="40" alt="Three.js" title="Three.js" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/spring/spring-original.svg" height="40" alt="Spring" title="Spring" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/fastapi/fastapi-original.svg" height="40" alt="FastAPI" title="FastAPI" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/flask/flask-original.svg" height="40" alt="Flask" title="Flask" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/streamlit/streamlit-original.svg" height="40" alt="Streamlit" title="Streamlit" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/tomcat/tomcat-original.svg" height="40" alt="Apache Tomcat" title="Apache Tomcat" /></p>

<p align="center"><b>Data, infra &amp; design</b></p>
<p align="center"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/postgresql/postgresql-original.svg" height="40" alt="PostgreSQL" title="PostgreSQL" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/sqlite/sqlite-original.svg" height="40" alt="SQLite" title="SQLite" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/mysql/mysql-original.svg" height="40" alt="MySQL" title="MySQL" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/supabase/supabase-original.svg" height="40" alt="Supabase" title="Supabase" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/firebase/firebase-original.svg" height="40" alt="Firebase" title="Firebase" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/docker/docker-original.svg" height="40" alt="Docker" title="Docker" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/nginx/nginx-original.svg" height="40" alt="Nginx" title="Nginx" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/linux/linux-original.svg" height="40" alt="Linux" title="Linux" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg" height="40" alt="Git" title="Git" />&emsp;<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/figma/figma-original.svg" height="40" alt="Figma" title="Figma" /></p>

<!-- GitHub Stats -->
## Imperial Records

<div align="center">
  <img height="140em" src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=MyBROSKICicada3301&theme=radical" alt="GitHub stats" />
  <img height="140em" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=MyBROSKICicada3301&theme=radical" alt="Repos per language" />
  <img height="140em" src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=MyBROSKICicada3301&theme=radical" alt="Most-committed languages" />
</div>

<div align="center">
  <img src="https://quotes-github-readme.vercel.app/api?type=horizontal&theme=radical" alt="Random dev quote" />
</div>

<hr>

<p align="center"><sub>The Force is strong... but so are my runtime errors.</sub></p>
