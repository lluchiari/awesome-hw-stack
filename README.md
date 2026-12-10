<div align="center">

# awesome-hw-stack

**From components to kernel drivers.**<br>
A curated map of electronics knowledge, ordered from the physics of components up to firmware, protocols, embedded Linux and the business side of hardware.

[![Entries](https://img.shields.io/badge/entries-744-informational)](#contents) [![Link health](https://github.com/lluchiari/awesome-hw-stack/actions/workflows/link-health.yml/badge.svg)](https://github.com/lluchiari/awesome-hw-stack/actions/workflows/link-health.yml) [![Website](https://img.shields.io/badge/website-browse%20%26%20filter-8A2BE2)](https://lluchiari.github.io/awesome-hw-stack/) [![License: CC0-1.0](https://img.shields.io/badge/license-CC0--1.0-lightgrey)](LICENSE)

</div>

> This README is generated from [`data/`](data/) by [`scripts/build.py`](scripts/build.py). Edit the YAML files, not this file. Prefer filtering by level and type? Use the [website](https://lluchiari.github.io/awesome-hw-stack/explore/).

## How to read this list

| | |
|---|---|
| **Level** | 🟢 Beginner · 🟡 Intermediate · 🔴 Advanced · ⚪ All levels |
| **Type** | 📖 Article · 📘 Documentation · 📄 Application note / Datasheet / Paper · 📚 Book · 🎓 Course · 📺 Video / Channel · 🎙️ Podcast · 🛠️ Tool · 📦 Library / Repository · 📋 Curated list · 🌐 Website · ✍️ Blog · 💬 Forum / Community · 🏭 Vendor · 🎪 Event · 🗃️ Dataset |
| **Marks** | ⭐ Essential (exceptional source) · `PT` language other than English · 🗄️ Wayback Machine snapshot · ⚠️ offline · 🧊 archived repo · ⛔ discontinued |


61 of 744 entries are marked ⭐. The mark is reserved for exceptional sources, so most entries don't have it.

## Contents

1. **[🧭 Fundamentals & Learning](#-fundamentals--learning)** — [Courses & MOOCs](#courses--moocs) · [University course archives](#university-course-archives) · [Tutorial websites](#tutorial-websites) · [Free online books](#free-online-books) · [Books (reference only)](#books-reference-only) · [Research & papers](#research--papers)
2. **[🔩 Components & Materials](#-components--materials)** — [Passive components](#passive-components) · [Semiconductors & IC internals](#semiconductors--ic-internals) · [Magnetics](#magnetics) · [Sensors & encoders](#sensors--encoders) · [Optics](#optics) · [Connectors](#connectors) · [Marking codes & logos](#marking-codes--logos)
3. **[📐 Circuit Design & Simulation](#-circuit-design--simulation)** — [Analog & mixed-signal](#analog--mixed-signal) · [Power electronics & grounding](#power-electronics--grounding) · [RF & radar](#rf--radar) · [Optoelectronics & laser drivers](#optoelectronics--laser-drivers) · [Motors & motion control](#motors--motion-control) · [Reference designs](#reference-designs) · [Circuit simulators](#circuit-simulators) · [Calculators & engineering tools](#calculators--engineering-tools) · [Diagrams & datasheet tools](#diagrams--datasheet-tools)
4. **[🟩 PCB Design & EDA](#-pcb-design--eda)** — [EDA suites](#eda-suites) · [KiCad](#kicad) · [Altium](#altium) · [Eagle (legacy)](#eagle-legacy) · [Code-driven EDA](#code-driven-eda) · [Symbols, footprints & 3D models](#symbols-footprints--3d-models) · [Design guidelines & DFM](#design-guidelines--dfm) · [Gerber viewers](#gerber-viewers)
5. **[⚙️ Mechanical & Enclosures](#-mechanical--enclosures)** — [Mechanical CAD](#mechanical-cad) · [3D model libraries](#3d-model-libraries) · [Enclosures & mechanical parts](#enclosures--mechanical-parts) · [FEM & simulation](#fem--simulation)
6. **[🏭 Manufacturing & Sourcing](#-manufacturing--sourcing)** — [PCB fabrication & assembly](#pcb-fabrication--assembly) · [SMT, stencils & reflow](#smt-stencils--reflow) · [Soldering & rework](#soldering--rework) · [Part search & sourcing](#part-search--sourcing) · [Inventory management](#inventory-management) · [Retailers & kits](#retailers--kits)
7. **[🔬 Test, Measurement & Compliance](#-test-measurement--compliance)** — [Instruments & lab tools](#instruments--lab-tools) · [Measurement techniques](#measurement-techniques) · [Production test, ICT & HIL](#production-test-ict--hil) · [EMC & signal integrity](#emc--signal-integrity) · [Functional & product safety](#functional--product-safety) · [Thermal & thermography](#thermal--thermography) · [DAQ, LabVIEW & NI](#daq-labview--ni)
8. **[🧮 FPGA, CPLD & Chip Design](#-fpga-cpld--chip-design)** — [FPGA learning & boards](#fpga-learning--boards) · [CPLD, GAL & PLD](#cpld-gal--pld) · [HDL simulation & synthesis](#hdl-simulation--synthesis) · [HDL IP libraries](#hdl-ip-libraries) · [Architecture & system simulators](#architecture--system-simulators) · [Open silicon & IC design](#open-silicon--ic-design)
9. **[🧠 Microcontrollers & Firmware](#-microcontrollers--firmware)** — [ARM Cortex-M & STM32](#arm-cortex-m--stm32) · [AVR](#avr) · [PIC](#pic) · [ESP32 & ESP8266](#esp32--esp8266) · [Arduino](#arduino) · [Frameworks & libraries](#frameworks--libraries) · [Bootloaders & firmware update](#bootloaders--firmware-update) · [Debug & programming tools](#debug--programming-tools) · [Embedded best practices](#embedded-best-practices) · [Reference firmware to study](#reference-firmware-to-study)
10. **[🔌 Buses & Protocols](#-buses--protocols)** — [CAN bus fundamentals](#can-bus-fundamentals) · [CAN tools & libraries](#can-tools--libraries) · [SAE J1939 & DBC](#sae-j1939--dbc) · [CANopen](#canopen) · [Ethernet & Single Pair Ethernet](#ethernet--single-pair-ethernet) · [EtherCAT](#ethercat) · [USB](#usb) · [Wireless, BLE & cellular IoT](#wireless-ble--cellular-iot) · [Interfaces & other buses](#interfaces--other-buses) · [Industrial automation](#industrial-automation)
11. **[🐧 RTOS, Embedded Linux & Drivers](#-rtos-embedded-linux--drivers)** — [RTOS](#rtos) · [Embedded Linux, kernel & drivers](#embedded-linux-kernel--drivers) · [OS development](#os-development)
12. **[💻 Software & Tools](#-software--tools)** — [C & C++](#c--c) · [Python](#python) · [Qt](#qt) · [Design patterns & architecture](#design-patterns--architecture) · [Algorithms & data structures](#algorithms--data-structures) · [Signal processing](#signal-processing) · [Developer tools](#developer-tools) · [Git & collaboration](#git--collaboration) · [Coding challenges](#coding-challenges)
13. **[🕵️ Hardware Security & Reverse Engineering](#-hardware-security--reverse-engineering)** — [Reverse engineering](#reverse-engineering) · [Car & vehicle hacking](#car--vehicle-hacking) · [Tools](#tools) · [CTFs & wargames](#ctfs--wargames) · [Training platforms](#training-platforms) · [References & databases](#references--databases) · [Conferences](#conferences)
14. **[🚀 Open Hardware Projects](#-open-hardware-projects)** — [Automation, manufacturing & robotics](#automation-manufacturing--robotics) · [Motor control](#motor-control) · [Scientific & test instruments](#scientific--test-instruments) · [Consumer devices](#consumer-devices) · [Development boards](#development-boards) · [Vehicle telematics](#vehicle-telematics) · [Space](#space) · [Retro computing & cool hacks](#retro-computing--cool-hacks) · [Maker & Fab Academy docs](#maker--fab-academy-docs)
15. **[📣 Blogs, Channels & Communities](#-blogs-channels--communities)** — [Blogs](#blogs) · [YouTube channels](#youtube-channels) · [Podcasts](#podcasts) · [Forums & Q&A](#forums--qa) · [News & magazines](#news--magazines) · [Project-sharing platforms](#project-sharing-platforms) · [Events & conferences](#events--conferences) · [People to follow](#people-to-follow) · [Other awesome lists](#other-awesome-lists)
16. **[🔓 Open Hardware Movement](#-open-hardware-movement)** — [Talks](#talks) · [Papers](#papers) · [Books (reference only)](#books-reference-only-1) · [Podcasts & media](#podcasts--media) · [Guides, certification & journals](#guides-certification--journals) · [Training programs](#training-programs)
17. **[💼 Career & Business](#-career--business)** — [Interview preparation](#interview-preparation) · [Marketing for engineers](#marketing-for-engineers)
18. **[🇧🇷 Brasil (Português)](#-brasil-português)** — [Fornecedores de componentes](#fornecedores-de-componentes) · [Painéis, etiquetas & serviços](#painéis-etiquetas--serviços) · [NCM & importação](#ncm--importação) · [Comunidades & conteúdo](#comunidades--conteúdo) · [Conteúdo em português (todas as seções)](#conteúdo-em-português-todas-as-seções)

## 🧭 Fundamentals & Learning

*Courses, books, tutorial sites and research tools to build the base.*

### Courses & MOOCs

- 🔴 🎓 [Analog Circuit Design – Prof. Ali Hajimiri (Caltech)](https://youtube.com/playlist?list=PLc7Gz02Znph-c2-ssFpRrzYwbzplXfXUT) ⭐ — Full Caltech lecture series on analog circuit design.
- 🟢 🎓 [Complete Digital Electronics Course (Arabic)](https://youtube.com/playlist?list=PLww54WQ2wa5obq6IbRbIiql8oHaTUp3T_) `AR` — Arabic video course on digital electronics.
- 🟢 🎓 [Complete Practical Electronics Course (Arabic)](https://youtube.com/playlist?list=PLww54WQ2wa5rOJ7FcXxi-CMNgmpybv7ei) `AR` — Arabic video course on practical electronics.
- ⚪ 🎓 [Coursera – Electrical Engineering](https://www.coursera.org/browse/physical-science-and-engineering/electrical-engineering) — Coursera's catalogue of electrical engineering courses, some with free audit.
- 🟢 🎓 [DistroForge Learn](https://distroforge.com/learn) — Free courses on how the electric distribution grid works: AC power, transformers, protection coordination, reliability, and field safety.
- ⚪ 🎓 [edX – Electronics](https://www.edx.org/learn/electronics) — Electronics courses from universities on edX.
- 🟢 🎓 [Khan Academy – Electrical Engineering](https://www.khanacademy.org/science/electrical-engineering) — Non-profit learning platform with a full course on electrical engineering and related topics.
- 🟢 🎓 [MIT 6.002 Circuits and Electronics (OCW)](https://ocw.mit.edu/courses/electrical-engineering-and-computer-science/6-002-circuits-and-electronics-spring-2007/) ⭐ — MIT OpenCourseWare introductory course on circuits and electronics.
- ⚪ 🎓 [MOOC List – Electronics](https://www.mooc-list.com/categories/eng-electronics) — MOOC search engine that gathers electronics courses from all online MOOC platforms.
- 🟢 🎓 [NEETS (Navy Electricity and Electronics Training Series)](https://www.fcctests.com/neets/Neets.htm) — U.S. Navy Non-Resident Training Course Material.
- ⚪ 🎓 [NPTEL](https://nptel.ac.in/course.html) — Free Indian university courses in electronics, electrical and communication engineering.
- 🟡 🎓 [NXP University Programs Knowledge Base](https://community.nxp.com/t5/University-Programs-Knowledge/tkb-p/uvp%40tkb) — Lab material and courseware from NXP's university program.
- 🟡 🎓 [Professional Electronics Design (Arabic)](https://youtube.com/playlist?list=PLww54WQ2wa5oKEhE_D3UVbKWwml8o8_Fu) `AR` — Arabic video course on professional electronic design.
- 🟡 🎓 [Professional PCB Design (Arabic)](https://www.youtube.com/playlist?list=PLww54WQ2wa5pBm96kQTkqAyMXn9F4Q0i9) `AR` — Arabic video course on PCB design.
- 🔴 🎓 [Stanford EE261 – The Fourier Transform and its Applications](https://see.stanford.edu/Course/EE261) ⭐ — Brad Osgood's full lecture course with notes; the reference for Fourier analysis.
- ⚪ 🎓 [TutorialSearch](https://tutorialsearch.io/) — Free cross-platform search engine indexing 50,000+ tutorials from Udemy, Skillshare, Pluralsight, and other major learning platforms across 45+ categories.
- ⚪ 🎓 [Udemy – Electronics courses](https://www.udemy.com/topic/electronics/) — Paid electronics courses on Udemy, often discounted.

### University course archives

- 🟡 🎓 [Berkeley EECS](http://inst.eecs.berkeley.edu/classes-eecs.html) — Comprehensive EE & CS course website archives.
- 🔴 🎓 [Dr. Jacob Baker](http://cmosedu.com) — CMOS circuit design courses and tutorials by Prof. R. Jacob Baker.
- 🟡 🎓 [Electronics 3 (Algonquin College)](https://elearning.algonquincollege.com/coursemat/saurioc/electron-3.htm) — Course notes on op-amps, filters and power electronics.
- 🟡 🎓 [Filtros – Prof. Petry (CEFET)](https://professorpetry.com.br/Ensino/Repositorio/Docencia_CEFET/PI-1/2011_1/) `PT` — Course material on analog filters.
- 🟡 🌐 [James M. Conrad – Educational materials](https://webpages.charlotte.edu/~jmconrad/EducationalMaterials/index.html) — Embedded systems course materials from UNC Charlotte.
- 🟡 🎓 [UT Austin course archives (Abraham, McDermott, Valvano)](https://www.cerc.utexas.edu/~jaa/teaching.html) — Course materials from UT Austin professors, including Valvano's embedded systems classes.

### Tutorial websites

- 🟢 🌐 [Adafruit Learning System](https://learn.adafruit.com/) — Thousands of guides for Adafruit products, projects and electronics topics.
- 🟢 🌐 [AirgapFlux](https://explore.airgapflux.in/) — A collection of electrical (power and energy) and electronic engineering (+control and DSP) resources.
- 🟢 🌐 [All About Circuits](https://www.allaboutcircuits.com/education/) ⭐ — Offers a wide variety of learning resources including textbooks, video lectures and worksheets.
- 🟢 🌐 [Electronics Club](https://electronicsclub.info/) — A website for anyone wishing to learn about electronics or build simple projects. Written for beginners but used by many others as a quick reference.
- ⚪ 🌐 [Electronics Notes](https://www.electronics-notes.com/) ⭐ — Broad reference on electronics, components, radio and test methods.
- 🟢 🌐 [Electronics Tutorials](https://www.electronics-tutorials.ws/) — Very descriptive tutorials across many fields of electronics.
- 🟢 🌐 [ElectronicWings](https://www.electronicwings.com/) — Tutorials for AVR, PIC, ARM, ESP and sensors.
- 🟢 🌐 [Explore Embedded](https://exploreembedded.com/) — Embedded tutorials and dev board guides.
- 🟢 🌐 [Last Minute Engineers](https://lastminuteengineers.com/) — Clear tutorials on modules and sensors with Arduino and ESP.
- 🟢 🌐 [Microcontrollers Lab](https://microcontrollerslab.com/) — Tutorials and projects for many MCU families.
- 🟢 🌐 [SparkFun Learn – skills tutorials](https://learn.sparkfun.com/tutorials/tags/skill) — Technical tutorials on core EE skills from SparkFun.

### Free online books

- 🟢 📚 [Basic Electronics student handbook (CBSE)](http://cbseacademic.nic.in/web_material/Curriculum/Vocational/2018/Basic_Electronics_XI.pdf) — Free government textbook on diodes, rectifiers, transistors, SCR, DIAC and TRIAC.
- 🟢 📚 [Electronics textbook (Wikibooks PDF)](https://upload.wikimedia.org/wikipedia/commons/e/ee/Electronics.pdf) — Free textbook on electronic components and circuits, DC and AC analysis.
- 🟢 📚 [Lessons In Electric Circuits](https://www.ibiblio.org/kuphaldt/electricCircuits/) ⭐ — Free high quality textbooks and worksheets with emphasis on theory, simulation, and the socratic method.
- 🟢 📚 [Ultimate Electronics book](https://ultimateelectronicsbook.com/) — Free online book with interactive schematics and simulations by CircuitLab.

### Books (reference only)

- 🟢 📚 [Electrical Engineering 101 (Darren Ashby)](https://shop.elsevier.com/books/electrical-engineering-101/ashby/978-0-12-386001-9) — Practical basics of electronics theory and practice. Linked to the publisher (the original link pointed to an unofficial PDF copy).
- 🟢 📚 [Electronics: Circuits and Systems (Owen Bishop)](https://www.routledge.com/Electronics-Circuits-and-Systems/Bishop/p/book/9780080966342) — Accessible textbook covering analog, digital and system-level electronics. Linked to the publisher (the original link pointed to an unofficial PDF copy).
- 🟢 📚 [Engineering Circuit Analysis (Hayt, Kemmerly & Durbin)](https://www.mheducation.com/highered/product/engineering-circuit-analysis-hayt-kemmerly/M9780073545516.html) — Classic circuit analysis textbook with many worked problems. Linked to the publisher (the original link pointed to an unofficial PDF copy).
- 🟡 📚 [Foundations of Analog and Digital Electronic Circuits (Agarwal & Lang)](https://shop.elsevier.com/books/foundations-of-analog-and-digital-electronic-circuits/agarwal/978-1-55860-735-4) — MIT-style text bridging circuit theory and digital design. Linked to the publisher (the original link pointed to an unofficial PDF copy).
- 🟡 📚 [Microelectronic Circuits (Sedra & Smith)](https://global.oup.com/academic/product/microelectronic-circuits-9780190853464) — Standard university text on transistor-level circuits. Linked to the publisher (the original link pointed to an unofficial PDF copy).
- 🟡 📚 [The Art of Electronics (Horowitz & Hill), 3rd ed.](https://artofelectronics.net/) ⭐ — The reference book every electronics engineer should read. Linked to the official site (the original link pointed to an unofficial PDF copy). ISBN 9780521809269.

### Research & papers

- 🔴 🌐 [ACM Digital Library](https://dl.acm.org/) — ACM's archive of computing papers, journals and conference proceedings, including embedded and systems research.
- ⚪ 🌐 [Semantic Scholar](https://www.semanticscholar.org/) — AI-assisted search engine for scientific papers, with citation graphs and paper summaries.

**[⬆ back to contents](#contents)**

## 🔩 Components & Materials

*Passives, semiconductors, magnetics, optics, sensors, connectors and marking codes.*

### Passive components

- 🟡 📖 [Advances in film resistor technology](https://passive-components.eu/advances-in-film-resistor-technology/) — Thin and thick film resistor construction, stability and pulse handling.

### Semiconductors & IC internals

- 🔴 🌐 [Richi's Lab](https://www.richis-lab.de/index.htm) ⭐ — Decapped chips and die photos with analysis of IC internals.

### Magnetics

- 🟢 📖 [All about magnetization direction (K&J Magnetics)](https://www.kjmagnetics.com/blog.asp?p=magnetization-direction) — How magnet magnetization directions are specified and why they matter.
- 🔴 🌐 [e-Magnetica](https://www.e-magnetica.pl/doku.php/start) ⭐ — Encyclopedia of magnetism, magnetic materials, devices and sensors.
- ⚪ 🏭 [K&J Magnetics](https://www.kjmagnetics.com/) — Magnet supplier with excellent calculators and technical blog.
- 🟡 📦 [Magpylib](https://magpylib.readthedocs.io/en/stable/) — Python library for fast analytical magnetic field computation.
- 🟡 🛠️ [TI Magnetic Sense Simulator (TIMSS)](https://webench.ti.com/timss/) — Online simulator for Hall-effect sensor and magnet placement.

### Sensors & encoders

- 🟡 📖 [Magnetic angle sensors: resolution explained (MPS)](https://www.monolithicpower.com/en/magnetic-angle-sensors-resolution-explained) — Resolution, noise and accuracy in magnetic angle sensors.
- 🟡 📖 [Sinais de encoder incremental: HTL ou TTL (POSITAL)](https://www.posital.com/pt/produtos/interface-de-comunicacao/incremental/incremental-encoder.php) `PT` — Comparison of push-pull HTL and RS-422 TTL encoder outputs.

### Optics

- 🟡 🌐 [Edmund Optics Knowledge Center](https://www.edmundoptics.com/knowledge-center/) ⭐ — Application notes and tutorials on optics, lasers and imaging.
- 🟡 📖 [Introdução à safira óptica](https://chineselens.com/pt/introduction-to-optical-sapphire/) `PT` — Optical sapphire properties and uses.

### Connectors

- ⚪ 🏭 [Hirose Electric](https://www.hirose.com/en/product) — Connector manufacturer catalogue (board-to-board, FPC, RF).
- ⚪ 🏭 [Ladd Industries (DEUTSCH connectors)](https://laddinc.com/) — Distributor of DEUTSCH sealed connectors used in vehicles and industrial gear.
- ⚪ 🏭 [TKP Connectors](http://www.tkp.com.tw/en/index.html) — Terminals and connectors manufacturer (Taiwan).

### Marking codes & logos

- ⚪ 🌐 [ChipDocs – National Semiconductor](http://www.chipdocs.com/manufacturers/NSC.html) — Manufacturer logo and part references for National Semiconductor.
- ⚪ 📘 [Device marking conventions (TI/National)](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/151/devicemarkingconventions.pdf) — TI document explaining marking codes for National Semiconductor parts.
- ⚪ 🌐 [IC logos (Elnec)](https://www.elnec.com/en/support/ic-logos/?method=logo) ⭐ — Identify chip manufacturers by their package logo.
- ⚪ 🌐 [Yoo Need One - SMD Marking Database](https://smd.yooneed.one/) — Surface Mount Device (SMD) component marking database.

**[⬆ back to contents](#contents)**

## 📐 Circuit Design & Simulation

*Analog, power, RF, optoelectronics, motion, simulators and calculators.*

### Analog & mixed-signal

- 🔴 📖 [Resolving the Signal part 9: reducing reference noise in delta-sigma ADCs](https://www.allaboutcircuits.com/industry-articles/resolving-the-signal-part-9-reducing-reference-noise-delta-sigma-adc-circui/) — Precision ADC reference noise reduction techniques.

### Power electronics & grounding

- 🟡 📖 [Grounding DC power supplies (Control.com)](https://control.com/technical-articles/grounding-dc-power-supplies/) — When and how to ground DC supplies in industrial control panels.
- 🟡 🎓 [MPS webinars](https://www.monolithicpower.com/en/support/webinars.html) — Monolithic Power Systems webinars on power design, magnetics and sensors.

### RF & radar

- ⚪ 🌐 [Radartutorial](https://www.radartutorial.eu/) ⭐ — Complete radar course: basics, antennas, signal processing, systems.
- 🟡 🌐 [RF Cafe](https://www.rfcafe.com/index.htm) — RF engineering reference with formulas, tables and articles.
- 🔴 📦 [SAX](https://github.com/flaport/sax) — S-parameter frequency-domain circuit simulation in Python (JAX).

### Optoelectronics & laser drivers

- 🟢 📖 [Laser diode driver basics (Wavelength Electronics)](https://www.teamwavelength.com/laser-diode-driver-basics/) — Fundamentals of driving laser diodes safely.
- 🟡 📖 [Laser diodes and drivers – an improved primer (Codrey)](https://www.codrey.com/electronic-circuits/laser-diodes-drivers-an-improved-primer/) — Laser diode operation and constant-current driver circuits.

### Motors & motion control

- 🟢 📄 [Catálogo de motores de passo (Kalatec)](https://www.kalatec.com.br/wp-content/uploads/2019/09/Cat%C3%A1logo_Motores-de-Passo_Kalatec_08.2018.pdf) `PT` — Brazilian stepper motor catalogue with torque curves and wiring.
- 🟡 🏭 [Galil motion controllers](https://www.galil.com/motion-controllers) — Industrial motion controllers; good application notes on servo/stepper tuning.

### Reference designs

- 🟡 📘 [Vacuum robot reference designs (TI)](https://www.ti.com/solution/vacuum-robot) — TI system block diagrams and reference designs for robot vacuum subsystems.

### Circuit simulators

- ⚪ 🛠️ [Circuit JS/Falstad](http://www.falstad.com/circuit/circuitjs.html) — Free, open source online simulator with electron flow visualization (rewrite of original Java applet by Paul Falstad).
- 🟢 🛠️ [Circuits.io](https://circuits.io/) — Former Autodesk online simulator, now part of Tinkercad Circuits.
- ⚪ 🛠️ [CppSim](https://www.cppsim.com/) — Free, open source circuit simulator that leverages the C++ language to achieve very fast simulation times.
- 🟢 🛠️ [EEsim](https://github.com/danchitnis/EEsim) — SPICE circuit simulator that runs in the browser.
- ⚪ 🛠️ [EveryCircuit](https://everycircuit.com) — Free to try online, visual, interactive circuit simulator for simpler circuits.
- 🔴 🛠️ [GeckoCIRCUITS](https://github.com/geckocircuits/GeckoCIRCUITS) — Open-source power electronics circuit simulator.
- ⚪ 🛠️ [iCircuit](http://icircuitapp.com/) — Easy analog and digital circuit simulator with real-time analysis.
- ⚪ 🛠️ [LTspice](https://www.analog.com/en/design-center/design-tools-and-calculators/ltspice-simulator.html) — Industry-standard free SPICE simulator from Analog Devices. See also the unofficial LTwiki.
- 🟢 📖 [LTspice DC analysis tutorial](http://www.zen22142.zen.co.uk/ltspice/dccircuits.htm) — Simple LTspice exercises on DC circuits.
- ⚪ 🛠️ [Micro-Cap](http://www.spectrum-soft.com/download/download.shtm) — Professional-grade mixed signal simulator with wide variety of interactive simulation types.
- ⚪ 🛠️ [ngspice](http://ngspice.sourceforge.net/) — Open source SPICE circuit simulator.
- 🟢 🛠️ [Oregano](https://github.com/drahnr/oregano) — Schematic capture and circuit simulation front-end for Linux.
- ⚪ 🛠️ [Qucs](http://qucs.sourceforge.net/) — Open source, cross-platform, non-SPICE-based circuit simulator, with S-parameter and Harmonic Balance capability.
- ⚪ 🛠️ [Qucs-S](https://ra3xdh.github.io/) — Open source fork of Qucs using SPICE for simulation.
- ⚪ 🛠️ [QucsStudio](http://qucsstudio.de/) — Free, closed-source, Windows-only fork of Qucs with a similar interface, new engine, and more features.
- 🟢 🛠️ [SimulIDE](https://github.com/SimulIDE/SimulIDE) — Simple real-time circuit simulator that can also run AVR, PIC and Arduino firmware.
- 🟡 📦 [spyci](https://github.com/gmagno/spyci) — Python package to read SPICE raw output files.
- ⚪ 🛠️ [TINA-TI](http://www.ti.com/tool/TINA-TI) — Exclusive DesignSoft-TINA build for Texas Instruments, bundled with Texas Instruments Models.
- 🔴 🛠️ [XicTools](https://github.com/wrcad/xictools) — Circuit simulation (WRspice) and IC layout package.
- 🔴 🛠️ [Xyce](https://github.com/Xyce/Xyce) — Parallel SPICE-compatible simulator from Sandia National Laboratories.

### Calculators & engineering tools

- ⚪ 🛠️ [NinjaCalc](https://gbmhunter.github.io/NinjaCalc/) — An embedded engineering calculator toolbox for doing calculations in a breeze.
- ⚪ 🛠️ [OminiPCB Engineering Tools](https://ominipcb.com/engineering-tools) — Online PCB engineering calculators and tools for trace width, impedance, stack-up, vias, cost, weight, panelization, and manufacturing calculations.
- ⚪ 🛠️ [Saturn PCB Design Toolkit](https://saturnpcb.com/saturn-pcb-toolkit/) — Free PCB calculator for trace width, impedance, via current and more.

### Diagrams & datasheet tools

- 🔴 🛠️ [datasheet-scrubber](https://github.com/idea-fasoc/datasheet-scrubber) — Extracts key specifications from PDF datasheets automatically.
- ⚪ 🛠️ [Inkscape Electric Symbols](https://github.com/upb-lea/Inkscape_electric_Symbols) — Circuit drawing symbols for Inkscape.
- ⚪ 🛠️ [Tabula](http://tabula.ondata.it/) — Extract tabular data from a pdf, very useful for extracting pin tables or part characteristics from datasheets.
- ⚪ 🛠️ [WaveDrom](https://wavedrom.com/) — Create waveforms and timing diagrams from a JSON description file.
- ⚪ 🛠️ [WebPlotDigitizer](https://automeris.io/WebPlotDigitizer/) — Extract data from plots, charts, etc., very useful for getting part performance curves from datasheets.

**[⬆ back to contents](#contents)**

## 🟩 PCB Design & EDA

*EDA suites, KiCad and Altium ecosystems, libraries, code-driven EDA and design guides.*

### EDA suites

- ⚪ 🛠️ [Altium](https://www.altium.com/) — Professional PCB design suite.
- ⚪ 🛠️ [Altium CircuitMaker](https://circuitmaker.com/) — Free community PCB tool from Altium; designs are public.
- ⚪ 🛠️ [DesignSpark PCB](https://www.rs-online.com/designspark/pcb-software) — Gratis EDA package without restrictions, sponsored by RS Components.
- ⚪ 🛠️ [DipTrace](https://diptrace.com) — Quality Schematic Capture and PCB Design software with (pin and signal layer restricted) free version.
- ⚪ 🛠️ [Eagle (discontinued)](https://www.autodesk.com/products/eagle/overview) — Autodesk EAGLE reached end of life in June 2026; kept for legacy projects. Autodesk points users to Fusion Electronics. ⛔ *discontinued*
- ⚪ 🛠️ [EasyEDA](https://easyeda.com/) — Easy to use with both browser based and cross platform app versions. Integrates LCSC and JLCPCB component catalogs with 3D models.
- 🟡 🛠️ [Freerouting](https://github.com/freerouting/freerouting) — Open-source PCB autorouter that works with KiCad and other EDA tools via Specctra DSN.
- 🟢 🛠️ [Fritzing](http://fritzing.org/home/) — Open-source tool for breadboard diagrams, schematics and simple PCBs.
- ⚪ 🛠️ [gEDA](http://geda-project.org) — Another open source package, good for people that like scripting and makefiles, Linux and BSD only.
- ⚪ 🛠️ [Horizon EDA](https://github.com/horizon-eda/horizon) — A free and open source EDA tool with the focus on shortcut operation.
- ⚪ 🛠️ [KiCad](https://kicad.org/) ⭐ — Open-source EDA suite with schematic, PCB layout, push-and-shove router and 3D viewer.
- ⚪ 🛠️ [LibrePCB](https://librepcb.org/) — A new, powerful and intuitive EDA tool for everyone, cross-platform and GNU GPLv3.

### KiCad

- 🟢 📺 [AddOhms – custom Arduino design series](https://www.youtube.com/watch?v=5fvdxd0QhTw&list=PLRIGIzu0Z7KllhKqPsNDwitjpK45SHoKg) — Video series designing an Arduino-compatible board: schematic, PCB and test.
- 🟢 📺 [B. A. Bryce – KiCad PCB tutorial](http://babryce.com/kicad/tutorial.html) — Short yet efficient KiCad tutorial that uses an example to guide you through all the processes of creating a PCB.
- 🟢 📺 [Contextual Electronics' Getting to Blinky Tutorial](https://www.youtube.com/playlist?list=PLy2022BX6Eso532xqrUxDT1u2p4VVsg-q) — A more comprehensive beginner to intermediate video tutorial.
- 🟢 🎓 [Contextual Electronics' Shine on You Crazy KiCad](https://contextualelectronics.com/courses/shine-on-you-crazy-kicad/) — Beginner video tutorial that gets you to a manufactured board as quickly as possible.
- 🟡 🛠️ [InteractiveHtmlBom](https://github.com/openscopeproject/InteractiveHtmlBom) — A html BOM generation tool for manual pick and place.
- 🟡 📖 [Keyboard PCB Guide](https://github.com/ruiqimao/keyboard-pcb-guide) — Comprehensive written tutorial that takes you through creating a keyboard PCB.
- 🟡 🛠️ [KiBot](https://github.com/INTI-CMNB/KiBot) — Generate the fabrication and documentation files for your KiCad projects easily, repeatable, and most of all, scriptably.
- 🟢 📘 [KiCad cheatsheet](https://silica.io/wp-content/uploads/2018/06/kicad-cheatsheet.pdf) — Short PDF with KiCad menus and keyboard shortcuts.
- 🟡 🛠️ [kicad-boardview](https://github.com/whitequark/kicad-boardview) — Converts KiCad PCB layouts to the Boardview format used by repair and debug viewers.
- 🔴 🛠️ [kicad-footprint-generator](https://gitlab.com/kicad/libraries/kicad-footprint-generator) — Official scripts that generate the KiCad footprint library from parametric definitions.
- 🟡 🛠️ [kicad-jlcpcb-tools](https://github.com/Bouni/kicad-jlcpcb-tools) — KiCad plugin to generate JLCPCB fabrication and assembly files and pick parts.
- 🔴 🛠️ [kicad-library-utils](https://gitlab.com/kicad/libraries/kicad-library-utils) — Official checkers and helper scripts used to maintain KiCad libraries.
- 🔴 📦 [kicad-skip](https://github.com/psychogenic/kicad-skip) — Python library to read and edit KiCad schematic and layout files from scripts.
- ⚪ 💬 [KiCad.info Forums](https://forum.kicad.info) — User discussion and help forum.
- 🟢 🛠️ [KiCanvas](https://kicanvas.org/) — An open source online viewer of KiCad schematics and boards.
- 🟡 🛠️ [KiKit](https://github.com/yaqwsx/KiKit) — Panelization, fabrication outputs and automation for KiCad boards.
- 🟡 📦 [Kitspace KiCad footprint collection](https://github.com/kitspace/kicad_footprints) — Collection of all the KiCad footprints available online and some scripts to manage them.
- 🟡 🛠️ [Language PCB (syntax highlighting)](https://github.com/Alhadis/language-pcb) — Syntax highlighting for Gerber, Excellon and other PCB file formats.
- 🟡 🛠️ [PcbDraw](https://github.com/yaqwsx/PcbDraw) — Generate pretty board drawings and pinout diagrams from KiCad files.
- 🟡 📦 [SparkFun KiCad libraries](https://github.com/sparkfun/SparkFun-KiCad-Libraries) — SparkFun's symbol and footprint libraries for KiCad.
- 🟡 📋 [Xesscorp's list of KiCad 3rd party tools](https://github.com/xesscorp/kicad-3rd-party-tools) — Long list of third-party tools, plugins and scripts for KiCad.

### Altium

- 🟡 📦 [Altium Designer Libraries](https://www.altium.com/documentation/other_installers) — `.IntLib` and `.PcbLib` of electronic components from different manufacturers.
- 🔴 📘 [Altium Query Language reference](https://www.altium.com/documentation/altium-designer/query-language-reference-ad) — Reference for queries used in design rules, filters and selection in Altium Designer.
- 🟡 📦 [issus/altium-library](https://github.com/issus/altium-library) ⭐ — Open-source Altium database library with thousands of components and footprints.

### Eagle (legacy)

- 🟡 📦 [Adafruit Eagle Library](https://github.com/adafruit/Adafruit-Eagle-Library) — Adafruit's Eagle part library.
- 🟡 📦 [List of ULPs everyone should know](https://www.element14.com/community/community/eagle/blog/2015/01/19/eagle-ulps-every-user-should-know) — Eagle community list of essential User Language Programs (ULPs).
- 🟡 📦 [SparkFun Electronics Eagle Libraries](https://github.com/sparkfun/SparkFun-Eagle-Libraries) — SparkFun's Eagle part libraries.

### Code-driven EDA

- 🟡 🛠️ [atopile](https://github.com/atopile/atopile) ⭐ — Design circuit boards with code: reusable modules, constraints and a compiler that produces KiCad layouts.
- 🔴 🛠️ [CuFlow](https://github.com/jamesbowman/cuflow) — Experimental procedural PCB layout: describe the board in Python and generate Gerbers.
- 🔴 📦 [pcbflow](https://github.com/michaelgale/pcbflow) — Python PCB layout and design package based on CuFlow.
- 🟡 📦 [SKiDL](https://github.com/devbisme/skidl) — Describe circuit netlists in Python.
- 🟡 🛠️ [tscircuit](https://tscircuit.com) — Open source EDA package for schematic and PCB design using React.

### Symbols, footprints & 3D models

- 🟡 📦 [Antmicro hardware components](https://github.com/antmicro/hardware-components) — KiCad component library used across Antmicro's open boards.
- ⚪ 🌐 [Component Search Engine](https://componentsearchengine.com/) — Free symbols, footprints and 3D models for many CAD tools.
- ⚪ 🌐 [SnapEDA](https://www.snapeda.com/) — Free symbols, footprints and 3D models for KiCad, Altium, Eagle and more.
- ⚪ 🌐 [Ultra Librarian](https://www.ultralibrarian.com/) — Free CAD library of symbols, footprints and 3D models from manufacturers.

### Design guidelines & DFM

- 🟡 📖 [Design for manufacture and assembly (Surface Mount Process)](https://www.surfacemountprocess.com/design-for-manufacture-and-assembly.html) — DFM/DFA rules for SMT boards: pads, panels, fiducials, spacing.
- 🟢 📖 [How to design a motherboard for your electronics project](https://www.staycaffeinated.com/2021/02/21/how-to-design-a-motherboard-for-your-project-part-1) — Introductory tutorial on Schematic & PCB design.
- 🟢 📖 [PCB Design Tutorial (David L. Jones)](http://www.alternatezone.com/electronics/files/PCBDesignTutorialRevA.pdf) — Long, detailed classic guide covering the whole PCB design process.
- 🟢 📖 [Top 5 PCB Design Guidelines Every PCB Designer Needs to Know](https://resources.altium.com/pcb-design-blog/top-pcb-design-guidelines-every-pcb-designer-needs-to-know) — General PCB design guidelines from Altium.
- 🟢 📖 [Upverter](https://upverter.com/) — Cloud-based schematic and PCB design tool.

### Gerber viewers

- ⚪ 🛠️ [CircuitPeople](https://circuitpeople.com) — No frills 2D layer viewer for Gerbers, without the excessive processing.
- ⚪ 🛠️ [GC-Prevue](http://www.graphicode.com/GC-Prevue_Gerber_Viewer) — Commercial Gerber viewer with a free version; handles some files better than Gerbv.
- ⚪ 🛠️ [Gerblook](https://www.gerblook.org/) — Online Gerber viewer powered by Gerbv.
- ⚪ 🛠️ [Gerbv](http://gerbv.geda-project.org/) — Excellent Gerber viewer for Linux and BSD.
- ⚪ 🛠️ [Mayhew Labs 3dpcb](http://mayhewlabs.com/3dpcb) — Online 3D Gerber viewer.
- ⚪ 🛠️ [Reference Gerber Viewer](https://gerber.ucamco.com/) — Free and online Gerber viewer developed by Ucamco.
- ⚪ 🛠️ [Salitronic Gerber Analyzer](https://salitronic.com/gerber_analyzer) — Free in-browser viewer for Gerber, ODB++ and IPC-2581. Shows each layer and the assembled board, and runs a DRC, a layer diff and a pick-and-place view. No install or sign-up.
- ⚪ 🛠️ [Stackrate Viewer](https://stackrate.de/viewer/) — Easy to use online gerber viewer with trace hovering and measurement tools.
- ⚪ 🛠️ [Tracespace Viewer](https://tracespace.io/) — Gerber viewer that lets you inspect the individual layers as well as the board preview.
- ⚪ 🛠️ [ZofZPCB](https://www.zofzpcb.com/) — Free 3D Gerber viewer.

**[⬆ back to contents](#contents)**

## ⚙️ Mechanical & Enclosures

*Mechanical CAD, 3D models, enclosures and simulation.*

### Mechanical CAD

- 🟢 📺 [Andrew CAD (YouTube)](https://www.youtube.com/c/AndrewCAD/videos) — FreeCAD tutorials from first sketch to full parametric parts.
- ⚪ 📺 [CAD CAM Lessons (YouTube)](https://www.youtube.com/channel/UCMDxOMPPh5i92Bahyg8BbdQ) — Large library of FreeCAD and CAM tutorials, from basics to toolpaths.
- 🟡 🛠️ [CadQuery](https://github.com/CadQuery/cadquery) — Parametric 3D CAD with Python scripts.
- ⚪ 🛠️ [FreeCAD](https://www.freecad.org/) — A mechanical computer-aided design program for designing 3D parametric parts.
- 🟢 📺 [FreeCAD practice part – Joko Engineering](https://www.youtube.com/watch?v=1Ns_pZRUwFQ) — Step-by-step modelling of a practice part in FreeCAD, good first exercise.
- 🟡 📺 [FreeCAD: working with imported STEP files](https://www.youtube.com/watch?v=gfo9BnqN8j8) — How to import, inspect and modify STEP models in FreeCAD.
- 🟡 🛠️ [KiCad StepUp](https://github.com/easyw/kicadStepUpMod) — A mechanical collaboration tool for moving projects between KiCad and FreeCAD.
- 🟢 🛠️ [OpenSCAD](https://openscad.org/) — Script-based solid 3D CAD modeller.

### 3D model libraries

- ⚪ 🌐 [3D ContentCentral](https://www.3dcontentcentral.com/) — Free supplier CAD models (STEP, SolidWorks) for mechanical and electronic parts.
- ⚪ 🌐 [GrabCAD Library](https://grabcad.com/library) — Community library of CAD models, including many electronic components.
- ⚪ 🌐 [TraceParts](https://www.traceparts.com/) — Supplier CAD catalogues in all major formats.

### Enclosures & mechanical parts

- ⚪ 🏭 [Essentra Components (Brasil)](http://www.essentracomponents.com.br/) `PT` — Cable management, protective caps, feet and PCB hardware.
- ⚪ 🏭 [OKW Enclosures](https://www.okw.com/) — Plastic and aluminium enclosures with accessories and customisation.

### FEM & simulation

- 🔴 🛠️ [Elmer](https://github.com/ElmerCSC/elmerfem) — A software suite for running finite element method simulations.

**[⬆ back to contents](#contents)**

## 🏭 Manufacturing & Sourcing

*PCB fabs, SMT and soldering, part search, inventory and retailers.*

### PCB fabrication & assembly

- ⚪ 🏭 [Aisler](https://aisler.net) — Affordable quality circuit boards made in and shipped from Europe (Germany).
- ⚪ 🏭 [American Standard Circuits](https://www.asc-i.com/) — US PCB manufacturer with technical resources on RF, metal-core and flex boards.
- ⚪ 🏭 [Dirty PCBs](http://dirtypcbs.com/store/pcbs) — Low cost PCB batching service that prides itself on its "dirty" quality.
- ⚪ 🏭 [JLCPCB](https://jlcpcb.com/) — Low-cost PCB fabrication with in-house SMT assembly.
- ⚪ 🏭 [OSH Park](https://oshpark.com) — Low cost PCB batching service with high quality boards with a signature purple silkscreen.
- ⚪ 🏭 [PCBShopper](https://pcbshopper.com/) — Comparison service for quite a lot of different PCB batching and assembly services.
- ⚪ 🏭 [PCBWay](https://www.pcbway.com/) — Low cost PCB batching service with PCBA, CNC and 3D-Printing services.
- ⚪ 🏭 [Prusa Research](https://www.prusa3d.com/) — 3D printer maker that publishes its printer designs openly.

### SMT, stencils & reflow

- 🟡 🌐 [Surface Mount Process](https://www.surfacemountprocess.com/) ⭐ — Practical knowledge base on SMT: paste, stencils, reflow profiles and defects.

### Soldering & rework

- 🟢 📖 [Soldering is Easy (comic)](https://mightyohm.com/blog/2011/04/soldering-is-easy-comic-book/) — Comic book that goes over the basics of soldering that has been translated into quite a few languages.
- 🟢 📖 [Uses of Different Soldering Iron Tips](https://www.instructables.com/id/Uses-of-Different-Soldering-Iron-Tips/) — What each soldering iron tip shape is good for.

### Part search & sourcing

- ⚪ 🌐 [Findchips](https://www.findchips.com/) — Part search across distributors from Supplyframe.
- ⚪ 🌐 [ICBOMS](https://icboms.com) — Open electronic component search engine, BOM management platform, and semiconductor distribution database.
- ⚪ 🌐 [JLCSearch](https://jlcsearch.tscircuit.com) — Find the most popular in-stock JLC components for different categories.
- ⚪ 🌐 [Octopart](https://octopart.com) — The best-known part search engine for price and stock across distributors.
- ⚪ 🌐 [Parts.io](https://parts.io/) — Part search engine from Supplyframe focused on discovering new parts.
- ⚪ 🌐 [RoboPartPicker](https://robopartpicker.com) — Compiles bills of materials from open robotics projects and tracks parts sourcing, keeping unresolved and unpriced lines visible instead of dropping them.

### Inventory management

- ⚪ 🛠️ [InvenTree](https://inventree.org) — Open source web service for managing part inventory with parametric search, extensive API and plugin system.
- ⚪ 🛠️ [Part-DB](https://github.com/Part-DB/Part-DB) — Another open source web service for managing part inventory with a permission system and a good barcode generator.
- ⚪ 🛠️ [PartsBox](https://partsbox.io) — Web service to manage your part inventory with a nice user interface and Octopart integration.
- ⚪ 🛠️ [Storing your electronic components (Reddit)](https://es.reddit.com/r/electronics/comments/7xz1vs/tip_storing_your_electronic_components/) — Reddit thread with lots of ways to store your components.

### Retailers & kits

- 🟢 🏭 [AdaBox](https://www.adafruit.com/adabox/) — Quarterly Adafruit subscription box with curated products and projects.
- ⚪ 🏭 [Adafruit](https://www.adafruit.com/) — Retailer and designer of open-source boards with excellent tutorials.
- 🟢 🏭 [HackerBoxes](https://hackerboxes.com/) — Monthly subscription box with projects, components and tools.
- ⚪ 🏭 [SparkFun](https://www.sparkfun.com/) — Retailer and designer of open source electronics development boards and other equipment and materials with excellent accompanying tutorials.
- ⚪ 🏭 [Tindie](https://www.tindie.com) — Marketplace for electronics makers to sell low volume batches of their own designs.

**[⬆ back to contents](#contents)**

## 🔬 Test, Measurement & Compliance

*Instruments, measurement technique, production test, EMC, safety, thermal and DAQ.*

### Instruments & lab tools

- 🟡 🛠️ [DSRemote](https://www.teuniz.net/DSRemote/) — Open-source remote control and waveform capture for Rigol scopes.
- 🟡 🛠️ [IIO Oscilloscope](https://github.com/analogdevicesinc/iio-oscilloscope) — GUI to capture and plot data from Linux IIO devices such as ADCs and SDRs.
- 🔴 🛠️ [ngscopeclient](https://github.com/ngscopeclient/scopehal-apps) — High-performance open-source oscilloscope client and protocol analysis.
- 🟡 🛠️ [Scopy](https://github.com/analogdevicesinc/scopy) — Software oscilloscope, spectrum analyser and signal toolkit for ADALM2000 and other ADI hardware.
- 🟡 🛠️ [sigrok / PulseView](https://sigrok.org/) — Open-source signal analysis suite for logic analyzers, scopes and multimeters.
- 🟡 📖 [Using a Rigol DS1074Z under Linux with PulseView](https://skyboo.net/2019/03/using-rigol-ds1074z-oscilloscope-under-linux-and-pulseview/) — Capture data from a Rigol scope with sigrok/PulseView.
- 🟡 🛠️ [wavebin](https://github.com/sam210723/wavebin) — Viewer and converter for oscilloscope waveform captures.
- 🟡 🛠️ [WaveForms Live](https://github.com/Digilent/waveforms-live) — Browser-based waveform viewer for Digilent instruments.

### Measurement techniques

- 🟡 📄 [Floating Oscilloscope Measurements and Operator Protection (Tektronix)](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection) — Safety and technique for measuring non-ground-referenced signals.
- 🟡 📄 [Fundamentals of Floating Measurements and Isolated-Input Oscilloscopes (Tektronix)](https://download.tek.com/document/3AW_19134_2_MR_Letter.pdf) — Primer on isolated-input scopes and common-mode issues.
- 🟡 📄 [The Three Facets of Floating Measurements (Tektronix)](https://www.tek.com/en/documents/application-note/three-facets-floating-measurement-solutions) — Differential, isolated and floating scope measurements compared.

### Production test, ICT & HIL

- 🔴 🛠️ [Jumpstarter](https://github.com/jumpstarter-dev/jumpstarter) — Open source hardware-in-the-loop testing framework for automated testing on real and virtual hardware with CI/CD integration.
- 🟡 📖 [PCB Bring-Up Checklist](https://pcbwiki.com/learn/pcb-bring-up-checklist) — A source-bounded, nine-stage workflow for inspection, controlled first power, rail checks, programming, interfaces, thermal checks, and a reproducible known-good baseline.
- 🟡 🏭 [Promax pogo test pins](https://promaxpogopin.com/pogo-test-pin/) — Pogo pin manufacturer for test fixtures and bed-of-nails.
- 🟢 📖 [What is ICT – in-circuit test (Electronics Notes)](https://www.electronics-notes.com/articles/test-methods/automatic-automated-test-ate/ict-in-circuit-test-what-is-primer.php) — How bed-of-nails in-circuit testing works and its trade-offs.

### EMC & signal integrity

- 🟡 🏭 [Antenna Test Lab](https://antennatestlab.com/) — Antenna test lab with useful articles on antenna measurements and certification.
- 🔴 📚 [Electromagnetic Compatibility Engineering (Henry W. Ott)](https://www.wiley.com/en-us/Electromagnetic+Compatibility+Engineering-p-9780470189306) ⭐ — The standard reference on EMC design: grounding, shielding, filtering and PCB layout. ISBN 9780470189306.
- 🔴 📚 [High-Speed Digital Design: A Handbook of Black Magic (Johnson & Graham)](https://www.informit.com/store/high-speed-digital-design-a-handbook-of-black-magic-9780133957242) — Classic on high-speed digital signals, transmission lines and grounding. ISBN 9780133957242.
- 🟡 🌐 [LearnEMC](https://learnemc.com/) ⭐ — Free EMC tutorials, calculators and design guidelines by Todd Hubing.
- 🔴 📖 [PCB design techniques for lowest-cost EMC compliance (Keith Armstrong)](http://www.compliance-club.com/archive/keitharmstrong/design_techniques5.html) ⭐ — Classic series on PCB layout for EMC.
- 🟡 📚 [Signal and Power Integrity – Simplified (Eric Bogatin), 3rd ed.](https://www.informit.com/store/signal-and-power-integrity-simplified-9780134513416) — Intuitive treatment of SI/PI: impedance, reflections, crosstalk and PDN design. ISBN 9780134513416.

### Functional & product safety

- 🟡 📄 [Implementing IEC/UL 60730 safety standards (NXP)](https://www.nxp.com/files-static/training_pdf/WBNR_FTF10_ENT_F0714.pdf) ⭐ — Training deck on Class B software self-tests for appliance safety.

### Thermal & thermography

- 🔴 💬 [Extracting temperature data from FLIR images (ResearchGate)](https://www.researchgate.net/post/How-do-I-extract-floating-point-temperature-data-from-FLIR-B335-IR-camera-images) — Methods for converting raw FLIR data to temperatures.
- 🔴 💬 [FLIR metadata format (FLIR developer forum)](https://developer.flir.com/forums/topic/metadata-format/) — Discussion of FLIR radiometric metadata.
- 🔴 📘 [FLIR tags (ExifTool)](https://exiftool.org/TagNames/FLIR.html) — Metadata tags in FLIR radiometric images, needed to extract temperatures.
- 🔴 🗃️ [FLIR thermal dataset for algorithm training](https://www.flir.com/oem/adas/adas-dataset-form/) — Free annotated thermal image dataset (ADAS).

### DAQ, LabVIEW & NI

- 🟡 🌐 [Data acquisition systems (Industrial Electronics)](https://www.industrial-electronics.com/DAQ/index.html) — Reference material on DAQ hardware and signal conditioning.
- 🟢 ✍️ [Halvorsen.blog (The Technical Guy)](https://www.halvorsen.blog/) — Tutorials on LabVIEW, Python, DAQ and control systems.
- 🟡 🌐 [LabVIEW Wiki](https://labviewwiki.org/wiki/Home) — Community wiki for LabVIEW development.
- 🟡 📘 [NI-XNET C API reference](https://www.ni.com/docs/en-US/bundle/ni-xnet-api-ref/page/ni-xnet-api-ref/reference_c.html) — Official C API reference for NI-XNET.
- 🟡 📦 [nixnet-python](https://github.com/ni/nixnet-python) — Python API for NI-XNET CAN, LIN and FlexRay interfaces.
- 🟡 📦 [npTDMS](https://github.com/adamreeve/npTDMS) — Python library to read and write NI TDMS files from LabVIEW.

**[⬆ back to contents](#contents)**

## 🧮 FPGA, CPLD & Chip Design

*FPGAs, PLDs, HDL tooling and open-source silicon.*

### FPGA learning & boards

- 🟡 📦 [Fomu](https://github.com/im-tomu/fomu-hardware) — Tiny FPGA board that fits inside a USB port.
- 🟡 🌐 [fpga4fun](https://www.fpga4fun.com/) — Classic FPGA project tutorials (UART, VGA, SPI, HDMI).
- 🔴 📦 [GMM-7550](https://github.com/ak-fau/gmm7550) — Open module for the CologneChip GateMate FPGA.
- 🟢 🎓 [HDLBits](https://hdlbits.01xz.net/) ⭐ — Browser-based Verilog exercises with instant simulation feedback.
- 🟢 📦 [iCEBreaker](https://codeberg.org/icebreaker-fpga/icebreaker) — Low-cost FPGA development board based around the Lattice iCE40.
- 🟡 📦 [Icepi Zero](https://github.com/cheyao/icepi-zero) — A Lattice ECP5-based FPGA development board in the form factor of the Raspberry Pi Zero.
- 🟢 🌐 [Nandland](https://nandland.com/) — Beginner FPGA tutorials in VHDL and Verilog.
- 🔴 📦 [PicoEVB](https://github.com/RHSResearchLLC/PicoEVB) — M.2 Artix-7 FPGA evaluation board.
- 🟡 📦 [Qomu](https://github.com/QuickLogic-Corp/qomu-dev-board) — QuickLogic eFPGA development board in a USB form factor.

### CPLD, GAL & PLD

- 🟡 📄 [ATF22V10C (Microchip)](https://www.microchip.com/wwwproducts/en/ATF22V10C) — Product page of the classic 22V10 SPLD.
- 🔴 📖 [ATF22V10C programming algorithm](https://www.ecstaticlyrics.com/electronics/ATF22V10C/) — Reverse-engineered programming algorithm for the ATF22V10C GAL.
- 🟢 📖 [How-to: programmable logic devices (Hackaday)](https://hackaday.com/2008/12/11/how-to-programmable-logic-devices-cpld/) — Intro to CPLDs with a hands-on example.

### HDL simulation & synthesis

- 🔴 🛠️ [Amaranth HDL](https://github.com/amaranth-lang/amaranth) — Python-based hardware description language.
- 🟡 📦 [cocotb](https://github.com/cocotb/cocotb) — Write HDL testbenches in Python.
- 🟡 📦 [d3-hwschematic](https://github.com/Nic30/d3-hwschematic) — Renders hardware netlists (e.g. from Yosys) as interactive schematics in the browser.
- 🟡 📦 [d3-wave](https://github.com/Nic30/d3-wave) — D3.js waveform viewer for the browser.
- 🟡 🛠️ [GHDL](https://github.com/ghdl/ghdl) — Open-source VHDL simulator (VHDL-87/93/2008), also usable with Yosys for synthesis.
- 🟡 🛠️ [GTKWave](https://github.com/gtkwave/gtkwave) — Waveform viewer for VCD/FST simulation output.
- 🟡 🛠️ [Icarus Verilog](http://iverilog.icarus.com/) — Free, open source verilog interpreter. Test benches are in behavioral verilog. Simulation is 4-state, and event-based.
- 🔴 🛠️ [Kactus2](https://github.com/kactus2/kactus2dev) — Graphical design environment for IP-XACT based SoC and IP packaging.
- 🔴 🛠️ [LiteX](https://github.com/enjoy-digital/litex) — Build FPGA SoCs from Python.
- 🟢 🛠️ [Logisim-evolution](https://github.com/logisim-evolution/logisim-evolution) — Visual digital logic designer and simulator, great for learning.
- 🔴 🛠️ [nextpnr](https://github.com/YosysHQ/nextpnr) — Portable FPGA place-and-route tool.
- 🟡 🛠️ [NVC](https://github.com/nickg/nvc) — Fast VHDL compiler and simulator.
- 🔴 🛠️ [SCViewer](https://github.com/Minres/SCViewer) — Eclipse-based viewer for VCD and SystemC transaction traces.
- 🟡 🛠️ [simview](https://github.com/pieter3d/simview) — Terminal-based SystemVerilog design browser and waveform viewer.
- 🟡 🛠️ [Sootty](https://github.com/Ben1152000/sootty) — Displays VCD waveforms in the terminal.
- 🟡 🛠️ [Surfer](https://surfer-project.org/) — An extensible and snappy waveform viewer.
- 🟡 🛠️ [Verilator](https://www.veripool.org/wiki/verilator) — Free, open source Verilog compiler. Test benches are in C++ or SystemC. Very fast, but limited to 2-state, cycle-based simulation, and synthesizeable code only.
- 🔴 📦 [verilog-vcd-parser](https://github.com/ben-marshall/verilog-vcd-parser) — C++ parser for Value Change Dump (VCD) files.
- 🔴 🛠️ [Yosys](https://yosyshq.net/yosys/) — A framework for RTL synthesis.

### HDL IP libraries

- 🔴 📦 [Analog Devices HDL](https://github.com/analogdevicesinc/hdl) — HDL reference designs and IP cores for Analog Devices converters and FPGA carrier boards.
- 🟡 📦 [async_fifo](https://github.com/dpretet/async_fifo) — Dual-clock asynchronous FIFO in Verilog, a common building block for clock-domain crossing.
- 🔴 📦 [BaseJump STL](https://github.com/bespoke-silicon-group/basejump_stl) — Large SystemVerilog standard library of reusable hardware components from the Bespoke Silicon Group.
- 🟡 📦 [basic_verilog](https://github.com/pConst/basic_verilog) — Collection of small, practical Verilog/SystemVerilog modules: debouncers, FIFOs, counters, CDC helpers.
- 🔴 📦 [Berkeley HardFloat](https://github.com/ucb-bar/berkeley-hardfloat) — IEEE floating-point units in hardware from UC Berkeley.
- 🔴 📦 [CVFPU (FPnew)](https://github.com/openhwgroup/cvfpu) — Parametric floating-point unit from the OpenHW Group, used in CORE-V cores.
- 🔴 📦 [lambdalib](https://github.com/siliconcompiler/lambdalib) — Hardware abstraction library that keeps RTL portable across process nodes and FPGAs.
- 🔴 📦 [lambdapdk](https://github.com/siliconcompiler/lambdapdk) — Collection of open-source process design kits packaged for SiliconCompiler.
- 🟡 📦 [libsv](https://github.com/bensampson5/libsv) — Parameterised SystemVerilog library of digital building blocks with tests.
- 🔴 📦 [mathlib](https://github.com/asfigo/mathlib) — SystemVerilog math library for verification and modelling.
- 🟡 📦 [OH! (Open Hardware) library](https://github.com/aolofsson/oh) — Verilog component library by Andreas Olofsson, from the Parallella/Epiphany projects.
- 🟡 📦 [Open Logic](https://github.com/open-logic/open-logic) — Vendor-independent FPGA standard library in VHDL: FIFOs, CDC, interfaces, AXI.
- 🔴 📦 [PULP common_cells](https://github.com/pulp-platform/common_cells) — SystemVerilog primitives used across the PULP RISC-V platform: arbiters, FIFOs, CDC, counters.
- 🟡 📦 [pzbcm](https://github.com/pezy-computing/pzbcm) — Basic common SystemVerilog modules from PEZY Computing.
- 🔴 📦 [pztb-core](https://github.com/pezy-computing/pztb-core) — Class libraries for building SystemVerilog testbenches.
- 🔴 📦 [ROHD-HCL](https://github.com/intel/rohd-hcl) — Reusable, configurable hardware components written with Intel's ROHD framework (Dart).
- 🔴 📦 [SURF](https://github.com/slaclab/surf) — Large VHDL library for FPGA development from SLAC: Ethernet, AXI, serial protocols, DSP.
- 🔴 📦 [vlsiffra](https://github.com/antonblanchard/vlsiffra) — Generator of fast standard-cell adders and multipliers for ASICs.

### Architecture & system simulators

- 🔴 🛠️ [ChampSim](https://github.com/ChampSim/ChampSim) — Trace-based simulator for microarchitecture studies (caches, prefetchers, branch predictors).
- 🔴 🛠️ [Dromajo](https://github.com/chipsalliance/dromajo) — RISC-V RV64GC functional emulator for co-simulation with RTL.
- 🔴 🛠️ [ESSENT](https://github.com/ucsc-vama/essent) — High-performance simulator generator for FIRRTL/Chisel designs.
- 🔴 🛠️ [FireSim](https://github.com/firesim/firesim) — FPGA-accelerated, cycle-accurate hardware simulation in the cloud.
- 🔴 🛠️ [gem5](https://github.com/gem5/gem5) — Modular platform for computer-system architecture research.
- 🔴 🛠️ [Konata](https://github.com/shioyadan/Konata) — Instruction pipeline visualiser for gem5 and other simulators.
- 🔴 📦 [libsystemctlm-soc](https://github.com/Xilinx/libsystemctlm-soc) — SystemC/TLM-2.0 co-simulation framework from Xilinx (AMD).
- 🔴 📦 [LWTR4SC](https://github.com/Minres/LWTR4SC) — Lightweight transaction recording for SystemC models.
- 🔴 🛠️ [MuchiSim](https://github.com/PrincetonUniversity/muchisim) — Cycle-level simulator for power, performance and area of multi-chiplet designs.
- 🔴 🛠️ [Noxim](https://github.com/davidepatti/noxim) — Network-on-chip simulator.
- 🔴 📦 [PySysC](https://github.com/accellera-official/PySysC) — Use SystemC models from Python.
- 🔴 🛠️ [Ramulator 2](https://github.com/CMU-SAFARI/ramulator2) — Cycle-accurate DRAM simulator.
- 🔴 🛠️ [SimEng](https://github.com/UoB-HPC/SimEng) — Fast, modifiable cycle-level CPU simulator framework.
- 🔴 🛠️ [SST](https://github.com/sstsimulator/sst-core) — Structural Simulation Toolkit for connecting simulated hardware components at scale.
- 🔴 📦 [SystemC Components](https://github.com/Minres/SystemC-Components) — Productivity library for SystemC simulation (tracing, registers, utilities).
- 🟡 🛠️ [TinyFive](https://github.com/OpenMachine-ai/tinyfive) — Lightweight RISC-V emulator and assembler in pure Python.

### Open silicon & IC design

- 🔴 🛠️ [Hdl21 Schematics](https://github.com/Vlsir/Hdl21Schematics) — Schematic capture for analog IC design built around the Hdl21 Python HDL.
- 🔴 🛠️ [IRSIM](https://github.com/RTimothyEdwards/irsim) — Switch-level simulator for digital transistor circuits.
- 🔴 🛠️ [KLayout](https://www.klayout.de/) — A tool for viewing and editing integrated circuit layouts.
- 🔴 🛠️ [LibreLane](https://fossi-foundation.org/librelane/) — An infrastructure library for creating integrated circuit design flows.
- 🔴 🛠️ [Magic](https://opencircuitdesign.com/magic/) — A VLSI layout tool, primarily used for analog layout.
- 🔴 🛠️ [Open Circuit Design](http://opencircuitdesign.com) — Tim Edwards' open-source chip design suite (Magic, Netgen, Qflow, XCircuit).
- 🔴 🛠️ [OpenRAM](https://openram.org/) — A framework for creating SRAM netlists, layouts, and more.
- 🔴 🛠️ [OpenROAD](https://theopenroadproject.org/) — An application that implements an RTL-to-GDSII flow.
- 🔴 🛠️ [SkyWater PDK](https://github.com/google/skywater-pdk) — A process design kit for SkyWater's 130 nm process node.
- 🔴 🛠️ [Xschem](https://github.com/StefanSchippers/xschem) — Schematic editor for VLSI, ASIC and analog custom designs, common in open-PDK flows.

**[⬆ back to contents](#contents)**

## 🧠 Microcontrollers & Firmware

*MCU families, frameworks, bootloaders, debug tools, best practices and reference code.*

### ARM Cortex-M & STM32

- 🟢 📖 [Getting started with Atollic TrueStudio and STM32](https://westsideelectronics.com/getting-started-with-atollic-truestudio-and-stm32/) — STM32 first steps (TrueStudio is now replaced by STM32CubeIDE). *Atollic TrueStudio is discontinued; the workflow carries over to STM32CubeIDE.*
- 🟢 🎓 [Keil Cortex-M Learning Platform](http://www2.keil.com/mdk5/learn) — Arm/Keil learning material for Cortex-M development with MDK.
- 🟡 📖 [ST STM32F0 review (Jay Carlson)](https://jaycarlson.net/pf/st-stm32f0/) — Hands-on review of the STM32F0 from the "$1 microcontroller" series.
- 🟡 📘 [STM32 MCU wiki (ST)](https://wiki.st.com/stm32mcu/wiki/Main_Page) ⭐ — Official ST wiki with tutorials on HAL, CubeIDE, peripherals and middleware.
- 🟢 📺 [STM32 tutorials (WebLearning playlist)](https://www.youtube.com/playlist?list=PLaSBRRMONZaaTOlA4T7OZw6fIEsmMM9fa) — Video series on STM32 peripherals.
- 🟡 📘 [STM32duino wiki](https://stm32duinoforum.com/forum/wiki_subdomain/index_title_Main_Page.html) — Archive of the STM32duino community wiki.

### AVR

- 🟡 📘 [avr-libc manual](https://www.nongnu.org/avr-libc/user-manual/modules.html) — Reference for the standard C library and headers of avr-gcc.
- 🟡 📦 [Peter Fleury – AVR software](http://www.peterfleury.epizy.com/avr-software.html) — Well-known AVR libraries for HD44780 LCD, I2C master and UART.
- 🟢 📖 [Program AVR using Arduino (Riktronics)](https://riktronics.wordpress.com/2016/07/26/program-avr-using-arduino-simplest-way/) — Use an Arduino as ISP to program bare AVR chips.
- 🟢 🌐 [RJHcoding](http://www.rjhcoding.com/index.php) — AVR bare-metal tutorials: GPIO, timers, ADC, UART, SD cards.
- 🟡 ✍️ [Technoblogy](http://www.technoblogy.com/) — David Johnson-Davies' ATtiny/AVR projects, full of clever low-level tricks.

### PIC

- 🟡 🛠️ [GPUTILS – GNU PIC utilities](https://gputils.sourceforge.io/) — Open-source assembler, linker and disassembler for PIC MCUs.
- 🟢 🎓 [MPLAB XC8 tutorials for absolute beginners (StudentCompanion)](https://www.studentcompanion.co.za/category/tutorials/mplab-xc8/) — Step-by-step PIC programming in C with XC8.
- 🟢 🌐 [PIC microcontroller tutorials (Microcontrollers Lab)](https://microcontrollerslab.com/category/pic-microcontroller-tutorials/) — Large collection of PIC peripheral tutorials.
- 🟢 📖 [PIC18F4550 I2C (ElectronicWings)](http://www.electronicwings.com/pic/pic18f4550-i2c) — I2C master tutorial on PIC18 with MPLAB.

### ESP32 & ESP8266

- 🟢 📦 [Arduino core for ESP32](https://github.com/espressif/arduino-esp32) — Official Arduino support for ESP32.
- 🟡 🛠️ [ESP-IDF](https://github.com/espressif/esp-idf) — Espressif's official development framework for ESP32 chips.
- 🟢 📖 [ESP32 OTA programming in Arduino IDE (Last Minute Engineers)](https://lastminuteengineers.com/esp32-ota-updates-arduino-ide/) — Basic over-the-air firmware updates on the ESP32.
- 🟢 📖 [ESP8266 NodeMCU access point web server (Random Nerd Tutorials)](https://randomnerdtutorials.com/esp8266-nodemcu-access-point-ap-web-server/) — Run a web server on the ESP8266 in AP mode.
- 🟢 🛠️ [ESPHome](https://github.com/esphome/esphome) — Configure ESP devices with YAML for home automation.
- 🟢 🌐 [Random Nerd Tutorials](https://randomnerdtutorials.com/) — Huge library of ESP32, ESP8266, Arduino and Raspberry Pi tutorials.

### Arduino

- 🟢 📖 [Custom characters on a 16x2 LCD (EngineersGarage)](https://www.engineersgarage.com/making-custom-characters-on-lcd-using-arduino/) — Create and display custom glyphs on HD44780 displays with Arduino.
- 🔴 📘 [garretlab – Arduino internals](https://garretlab.web.fc2.com/en/) — Detailed explanations of Arduino core functions and their implementation.
- 🟢 📋 [Unofficial list of 3rd-party board support URLs](https://github.com/arduino/Arduino/wiki/Unofficial-list-of-3rd-party-boards-support-urls) — Board manager URLs for non-official Arduino cores.
- 🟢 🛠️ [Wokwi](https://wokwi.com/) — Online simulator for Arduino, ESP32 and Raspberry Pi Pico.
- 🟢 📺 [XOD visual programming for Arduino](https://www.youtube.com/watch?v=qxjLH_3US04) — Program Arduino with visual node blocks.

### Frameworks & libraries

- 🔴 📦 [Embassy](https://github.com/embassy-rs/embassy) — Async embedded framework in Rust.
- 🟡 📦 [libopencm3](https://github.com/libopencm3/libopencm3) — Open-source low-level hardware library for ARM Cortex-M MCUs.
- 🟡 📦 [LVGL](https://github.com/lvgl/lvgl) — Embedded graphics library for MCU displays.
- 🟢 🛠️ [MicroPython](https://github.com/micropython/micropython) — Python 3 implementation for microcontrollers.
- 🟢 🛠️ [PlatformIO](https://github.com/platformio/platformio-core) — Cross-platform build system and library manager for embedded development.
- 🟡 📦 [TinyUSB](https://github.com/hathach/tinyusb) — Portable USB host/device stack for MCUs.

### Bootloaders & firmware update

- 🟡 📺 [Introduction to bootloader design for microcontrollers (ESDT ep. 1)](https://www.youtube.com/watch?v=fPDOMTqdfsY) — How MCU bootloaders work and how to design one.
- 🔴 📘 [Microchip Device Firmware Update (MDFU) protocol specification](https://ww1.microchip.com/downloads/aemDocuments/documents/DEV/ProductDocuments/SupportingCollateral/Microchip-Device-Firmware-Update-MDFU-Protocol-DS50003743.pdf) — Specification of Microchip's firmware update protocol.
- 🟡 🛠️ [Tiny PIC bootloader](http://www.etc.ugal.ro/cchiculita/software/picbootloader.htm) — Very small serial bootloader for PIC16/PIC18.

### Debug & programming tools

- 🟡 🛠️ [Black Magic Probe](https://github.com/blackmagic-debug/blackmagic) — JTAG/SWD probe with a built-in GDB server.
- 🟡 📖 [Convertendo ST-Link em J-Link (Embarcados)](https://embarcados.com.br/convertendo-st-link-em-um-j-link/) `PT` — How to reflash an ST-LINK as a SEGGER J-Link.
- 🟡 🛠️ [OpenOCD](https://github.com/openocd-org/openocd) — Open On-Chip Debugger for JTAG/SWD debugging and flashing.
- 🟡 🛠️ [probe-rs](https://github.com/probe-rs/probe-rs) — Modern debugging and flashing toolkit for ARM and RISC-V targets.
- 🔴 🛠️ [QEMU](https://github.com/qemu/qemu) — Machine emulator for running and debugging firmware and Linux images without hardware.
- 🟡 🛠️ [Renode](https://github.com/renode/renode) — Simulate MCUs and boards to test firmware without hardware.
- 🟡 🛠️ [stlink (open-source ST-LINK tools)](https://github.com/stlink-org/stlink) — Open-source flashing and debugging tools for STM32 with ST-LINK probes.

### Embedded best practices

- 🟡 ✍️ [Embedded Artistry](https://embeddedartistry.com/) ⭐ — Embedded software best practices, architecture and tooling.
- 🟡 ✍️ [Interrupt (Memfault)](https://interrupt.memfault.com/blog/) ⭐ — In-depth embedded firmware articles: debugging, CI, OTA, fault handling.
- 🟡 📚 [Making Embedded Systems (Elecia White), 2nd ed.](https://www.oreilly.com/library/view/making-embedded-systems/9781098151539/) ⭐ — Design patterns and practices for embedded software, from architecture to power. ISBN 9781098151546.

### Reference firmware to study

- 🟡 📦 [Bus Pirate firmware](https://github.com/BusPirate/Bus_Pirate) — Firmware of the classic multi-protocol hacking tool (I2C, SPI, UART, 1-Wire).
- 🔴 📦 [Marlin firmware](https://github.com/MarlinFirmware/Marlin) — Mature 3D-printer firmware; good real-world codebase for motion control, thermal control and HAL design.
- 🔴 📦 [VESC firmware (bldc)](https://github.com/vedderb/bldc) — Open-source motor controller firmware (FOC for BLDC/PMSM); excellent reference for motor control on STM32.

**[⬆ back to contents](#contents)**

## 🔌 Buses & Protocols

*CAN, J1939, CANopen, Ethernet, EtherCAT, USB, wireless and industrial networks.*

### CAN bus fundamentals

- 🟢 📖 [CAN bus: introduction and history (Altium)](https://resources.altium.com/p/Controller-Area-Network-Bus-Introduction-and-History) — Background and evolution of the CAN standard.
- 🟢 📖 [Controller Area Network: the protocol (Altium)](https://resources.altium.com/p/controller-area-network-bus-the-protocol) — Frames, arbitration and error handling explained.
- ⚪ 🏭 [CSS Electronics](https://www.csselectronics.com/) ⭐ — CAN loggers vendor whose free guides on CAN, J1939, CANopen and OBD2 are among the best introductions.
- 🟡 📖 [Designing CAN bus circuitry (Altium)](https://resources.altium.com/p/can-bus-designing-can-bus-circuitry) — Transceiver selection, termination and protection for CAN hardware.
- 🟡 📘 [Microcontrollers with CAN (Kvaser)](https://www.kvaser.com/about-can/can-controllers-transceivers/microcontrollers-with-can/) — Reference list of MCUs with built-in CAN controllers.

### CAN tools & libraries

- 🟡 🛠️ [can-utils](https://github.com/linux-can/can-utils) — SocketCAN user-space utilities (candump, cansend, cangen).
- 🟡 📦 [canmatrix](https://github.com/ebroecker/canmatrix) — Convert between CAN database formats (DBC, ARXML, KCD, XLS and more).
- 🟡 📦 [cantools](https://github.com/cantools/cantools) ⭐ — Parse DBC/KCD/ARXML and encode/decode CAN messages in Python.
- ⚪ 📋 [iDoka/awesome-canbus](https://github.com/iDoka/awesome-canbus) — Curated list of CAN bus tools, hardware, libraries and test equipment.
- 🟡 📦 [python-can](https://github.com/hardbyte/python-can) — CAN bus library for Python supporting many interfaces.
- 🟡 🛠️ [SavvyCAN](https://github.com/collin80/SavvyCAN) ⭐ — Cross-platform CAN capture, reverse-engineering and DBC tool.

### SAE J1939 & DBC

- 🟢 📖 [Beginner's guide to SAE J1939 embedded software development (Copperhill)](https://copperhilltech.com/blog/a-beginners-guide-to-sae-j1939-embedded-software-development/) — Where to start when writing J1939 firmware; the Copperhill blog has many more posts.
- 🟡 📖 [DBC format (SJSU Embedded Systems Learning Academy)](http://socialledge.com/sjsu/index.php/DBC_Format) — Explanation of DBC syntax with examples.
- 🟢 📘 [DBC introduction (Open Vehicles)](https://docs.openvehicles.com/en/latest/components/vehicle_dbc/docs/dbc-primer.html) — Primer on the DBC file format used to describe CAN signals.
- 🟡 📦 [decoda](https://github.com/andrewdodd/decoda) — Python library for decoding J1939 application data.
- 🟡 📖 [Introduction to the SAE J1939 standard (Burkhard Stubert)](https://embeddeduse.com/2020/01/17/introduction-to-the-sae-j1939-standard/) — Engineer's view of J1939 for embedded software developers.
- 🟢 📖 [J1939 Explained – A Simple Intro (CSS Electronics)](https://www.csselectronics.com/pages/j1939-explained-simple-intro-tutorial) ⭐ — Visual introduction to J1939 PGNs, SPNs and DBC decoding.
- 🔴 📦 [Open-SAE-J1939](https://github.com/DanielMartensson/Open-SAE-J1939) — Portable C implementation of the SAE J1939 stack.
- 🟡 📦 [opendbc](https://github.com/commaai/opendbc) — Large collection of DBC files for car CAN networks.
- 🟡 🛠️ [pretty_j1939](https://github.com/nmfta-repo/pretty_j1939) — Python tools to pretty-print J1939 logs (NMFTA).
- 🟢 📖 [SAE J1939: The Ultimate Guide (AutoPi)](https://www.autopi.io/blog/j1939-explained/) — Overview of J1939 messages, addressing and transport protocol.

### CANopen

- 🟡 🌐 [CAN in Automation – CANopen](https://www.can-cia.org/canopen) ⭐ — Official CiA pages on CANopen: object dictionary, PDO/SDO, profiles.
- 🔴 📦 [CanFestival](https://canfestival.org/) — Open-source CANopen master/slave stack.
- 🔴 📦 [CANopenNode](https://github.com/CANopenNode/CANopenNode) — Open-source CANopen protocol stack in C.

### Ethernet & Single Pair Ethernet

- 🟡 📄 [100BASE-T1 Ethernet: the evolution of automotive networking (TI)](https://www.ti.com/lit/wp/szzy009/szzy009.pdf) — White paper on single-pair automotive Ethernet.
- 🟢 📄 [AN1120 – Ethernet theory of operation (Microchip)](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ApplicationNotes/ApplicationNotes/01120a.pdf) ⭐ — Concise application note on Ethernet frames, PHY/MAC and protocols.
- 🟡 📺 [How to design 100BASE-TX Ethernet schematics (TI)](https://training.ti.com/how-design-100base-tx-ethernet-schematics) — Video training on PHY, magnetics and connector schematic design.
- 🟡 📄 [Single Pair Ethernet: implementing 10BASE-T1L (TDK)](https://product.tdk.com/en/techlibrary/applicationnote/single-pair-ethernet.html) — Application note on 10BASE-T1L design for industrial sensors.
- 🟢 🎓 [Vector e-learning: Ethernet addressing](https://elearning.vector.com/mod/page/view.php?id=156) — Free Vector e-learning module on Ethernet and IP addressing.

### EtherCAT

- 🔴 📦 [ecat_servo](https://github.com/kubabuda/ecat_servo) — Open EtherCAT CiA 402 servo drive implementation.
- 🔴 📖 [EtherCAT master (ERIKA Enterprise wiki)](https://www.erika-enterprise.com/wiki/index.php?title=EtherCAT_Master) — Notes on running an EtherCAT master on the ERIKA RTOS.
- 🟡 📺 [EtherCAT master software – from setup to application](https://www.youtube.com/watch?v=PHFZMir9mjk) — Video walkthrough of setting up an EtherCAT master application.
- 🟡 🌐 [EtherCAT Technology Group](https://www.ethercat.org/) ⭐ — Official EtherCAT organisation: specs overview, technology introduction and member products.
- 🔴 🛠️ [ethercat_qt_plot](https://github.com/vtretyakov/ethercat_qt_plot) — Qt plotting tool built on the IgH EtherCAT master.
- 🔴 🌐 [EtherLab](https://etherlab.org/en_GB) — Project site of the IgH EtherCAT master and EtherLab tools.
- 🔴 🛠️ [IgH EtherCAT master build guide (icshwi/etherlabmaster)](https://github.com/icshwi/etherlabmaster) — Scripts and notes for building and configuring the IgH EtherCAT master.
- 🔴 📦 [IgH EtherCAT Master for Linux](https://gitlab.com/etherlab.org/ethercat) — Official repository of the IgH EtherCAT master (bookmarked mirror replaced with upstream).
- 🔴 📦 [igus delta robot experiments](https://github.com/arwie/igus_delta_robot_experiments) — Real EtherCAT motion-control code (openIMC) for a delta robot.
- 🔴 📦 [Microchip Harmony 3 EtherCAT](https://microchip-mplab-harmony.github.io/ethercat/index.html) — EtherCAT slave library and applications for Microchip MCUs.
- 🔴 📦 [Open EtherCAT Society (SOEM/SOES)](https://github.com/OpenEtherCATsociety) — Home of SOEM (master) and SOES (slave), the open-source EtherCAT stacks.
- 🟢 📖 [What is EtherCAT? (acontis)](https://www.acontis.com/en/what-is-ethercat-communication-protocol.html) ⭐ — Clear explanation of EtherCAT frames, distributed clocks and topology.

### USB

- 🟢 📖 [An Introduction to USB Communication (Open4Tech)](https://open4tech.com/an-introduction-to-usb-communication-part-1/) — Gentle overview of USB packets, endpoints and transfer types.
- 🟡 📖 [USB in a NutShell (Beyond Logic)](https://www.beyondlogic.org/usbnutshell/usb1.shtml) ⭐ — The classic, still-relevant introduction to USB descriptors, transfers and enumeration.
- 🟡 📖 [USBDev.ru – restoring USB flash drives](https://www.usbdev.ru/articles/thestart/) `RU` — Guide to controller identification and low-level recovery tools for USB flash drives.

### Wireless, BLE & cellular IoT

- 🟢 📖 [Exploring the basics of Bluetooth Low Energy (All About Circuits)](https://www.allaboutcircuits.com/technical-articles/exploring-the-basics-of-bluetooth-low-energy-a-beginners-guide-to-ble/) — BLE roles, GATT, advertising and connections for beginners.
- 🟡 🎓 [Quectel Masterclass library](https://www.quectel.com/masterclass-library/) — Webinars on cellular IoT (LTE-M, NB-IoT, 5G), GNSS and module integration.

### Interfaces & other buses

- 🟡 🌐 [InterfaceBus](http://www.interfacebus.com/) — Reference on buses, connectors, pinouts and interface standards.

### Industrial automation

- 🟡 ✍️ [Automation Insights](https://automation-insights.blog/) — Engineers' blog on industrial automation: PLCs, sensors, IO-Link and machine safety.
- 🟡 ✍️ [Balluff Innovating Automation blog](https://www.innovating-automation.blog/) — Sensor and fieldbus vendor blog covering IO-Link, RFID, machine vision and Industry 4.0 topics.
- 🟡 🛠️ [OpenPLC Editor](https://github.com/thiagoralves/OpenPLC_Editor) — IEC 61131-3 PLC programming IDE for the open-source OpenPLC runtime.

**[⬆ back to contents](#contents)**

## 🐧 RTOS, Embedded Linux & Drivers

*Real-time kernels, embedded Linux, kernel and driver development, OS development.*

### RTOS

- 🔴 🛠️ [Apache NuttX](https://github.com/apache/nuttx) — POSIX-compliant RTOS for MCUs.
- 🟡 🌐 [ChibiOS](https://www.chibios.org/) — Free RTOS and HAL for STM32 and other MCUs.
- 🟡 📦 [FreeRTOS kernel](https://github.com/FreeRTOS/FreeRTOS-Kernel) — The most widely used small RTOS kernel.
- 🟡 🛠️ [Zephyr RTOS](https://github.com/zephyrproject-rtos/zephyr) — Scalable open-source RTOS with broad board support and device tree.

### Embedded Linux, kernel & drivers

- 🟡 🎓 [Bootlin training materials](https://bootlin.com/docs/) ⭐ — Free slides and labs for embedded Linux, kernel drivers, Yocto and Buildroot.
- 🟡 🛠️ [Buildroot](https://buildroot.org/) — Simple tool to build complete embedded Linux systems.
- 🟡 🛠️ [Elixir cross referencer (Bootlin)](https://elixir.bootlin.com/) — Browse and search Linux kernel, U-Boot and Zephyr sources by symbol.
- 🟡 📺 [Introduction to Embedded Linux (playlist)](https://www.youtube.com/watch?v=9vsu67uMcko&list=PLEBQazB0HUyTpoJoZecRK6PpDG31Y7RPB) — Video series on embedded Linux basics with Buildroot and Yocto.
- 🔴 📚 [Linux Device Drivers, 3rd ed. (Corbet, Rubini & Kroah-Hartman)](https://lwn.net/Kernel/LDD3/) — Classic driver book, freely available from LWN under a Creative Commons license (dated kernel version). ISBN 9780596005900.
- 🔴 🎓 [Linux Kernel Teaching (linux-kernel-labs)](https://linux-kernel-labs.github.io/) — University course with labs on kernel modules, drivers, interrupts and memory.
- 🟡 📋 [Low-Level Programming University](https://github.com/gurugio/lowlevelprogramming-university) ⭐ — Roadmap for becoming a low-level programmer: C, assembly, Linux kernel and device drivers.
- 🟡 📖 [So you want to build an embedded Linux system? (Jay Carlson)](https://jaycarlson.net/embedded-linux/) ⭐ — Hands-on comparison of embedded Linux SoCs with board designs and boot process.
- 🟢 🌐 [Tecmint](https://www.tecmint.com/) — Practical Linux how-tos for system administration and command-line work.
- 🔴 🛠️ [Yocto Project](https://www.yoctoproject.org/) — Framework for custom embedded Linux distributions.

### OS development

- 🔴 🌐 [OSDev Wiki](https://wiki.osdev.org/) ⭐ — The reference wiki for writing your own operating system: boot, memory management, interrupts, drivers.

**[⬆ back to contents](#contents)**

## 💻 Software & Tools

*C/C++, Python, Qt, design patterns, algorithms, DSP, Git and practice platforms.*

### C & C++

- 🟡 📖 [Beginner's Guide to Linkers](https://www.lurklurk.org/linkers/linkers.html) — Classic explanation of symbols, object files, static/dynamic linking and C++ name mangling.
- 🟢 🌐 [Cprogramming.com](https://www.cprogramming.com/) — Beginner-friendly C and C++ tutorials, quizzes and reference.
- 🟡 📺 [Learn Advanced C++ Programming (playlist)](https://www.youtube.com/playlist?list=PL6tEaVUU83w2__ngt9Ier5vAM1b9ZJgQi) — Video course on advanced C++: templates, STL, C++11 features, building a fractal app.
- 🔴 🎓 [Performance Ninja](https://products.easyperf.net/perf-ninja) ⭐ — Free hands-on course on low-level performance tuning: CPU caches, branch prediction, vectorisation.

### Python

- 🟢 📖 [How to visualize sound in Python](https://learnpython.com/blog/plot-waveform-in-python/) — Read WAV files and plot waveforms and spectra with Python.

### Qt

- 🟡 📘 [Blocking Fortune Client example](https://doc.qt.io/qt-6/qtnetwork-blockingfortuneclient-example.html) — Official example of synchronous networking inside a dedicated QThread.
- 🟡 📖 [How To Really, Truly Use QThreads (Maya Posch)](https://mayaposch.wordpress.com/2011/11/01/how-to-really-truly-use-qthreads-the-full-explanation/) ⭐ — The widely cited article that popularised the worker-object pattern for QThread.
- 🟡 📖 [How to use QThread properly (Viking Software)](https://www.vikingsoftware.com/how-to-use-qthread-properly/) — Worker-object vs subclassing QThread, with pitfalls explained.
- 🟡 📘 [Mandelbrot example (Qt threads)](https://doc.qt.io/qt-6/qtcore-threads-mandelbrot-example.html) — Official example of a worker QThread doing heavy rendering without blocking the GUI.
- 🟢 📋 [mikeroyal/Qt-Guide](https://github.com/mikeroyal/Qt-Guide) — Curated guide to Qt tools, libraries, learning resources and IDEs.
- 🟡 📘 [QSerialPort obsolete members (Qt 5.15)](https://doc.qt.io/qt-5/qserialport-obsolete.html) — Documents settingsRestoredOnClose and other legacy QSerialPort behaviour.
- 🟡 💬 [QSerialPort raises DTR on close (Qt Forum)](https://forum.qt.io/topic/52613/qserialport-sets-dtr-to-high-upon-closing-port-won-t-emit-readyready-when-dtr-is-otherwise-held-high) — Forum thread on QSerialPort toggling DTR on close and readyRead not firing, a common USB-serial gotcha.
- 🟢 🛠️ [Qss Stock](https://qss-stock.devsecstudio.com/) — Ready-made Qt Style Sheet (QSS) themes for Qt Widgets applications.
- 🟡 💬 [QtSerialPort and threads (Qt Forum)](https://forum.qt.io/topic/28145/solved-qtserialport-and-threads/7) — Discussion of running QSerialPort in worker threads correctly.
- 🟢 📘 [Threading Basics (Qt)](https://doc.qt.io/qt-6/thread-basics.html) — Official introduction to threads in Qt and when to use each threading technology.
- 🟡 📘 [Threads and QObjects](https://doc.qt.io/qt-6/threads-qobject.html) — Official guide to thread affinity, queued connections and signals across threads.

### Design patterns & architecture

- 🟡 📖 [Design Patterns in C++ (Medium)](https://medium.com/@lokeshbihani99/design-patterns-in-c-5cdf245d594d) — Walk-through of the classic GoF patterns implemented in modern C++.
- 🟡 📦 [Junzhuodu/design-patterns](https://github.com/Junzhuodu/design-patterns) — C++ implementations of all 23 GoF design patterns.
- 🟡 📖 [Modern C++ Design Patterns (GeeksforGeeks)](https://www.geeksforgeeks.org/modern-c-design-patterns-tutorial/) — Overview of creational, structural and behavioural patterns with C++ examples.
- 🟢 📖 [O que é SOLID](https://medium.com/desenvolvendo-com-paixao/o-que-%C3%A9-solid-o-guia-completo-para-voc%C3%AA-entender-os-5-princ%C3%ADpios-da-poo-2b937b3fc530) `PT` — Guide to the five SOLID principles of object-oriented design.

### Algorithms & data structures

- 🟡 🌐 [Projeto de Algoritmos em C (IME-USP)](https://www.ime.usp.br/~pf/algorithms/) ⭐ `PT` — Paulo Feofiloff's classic course notes on algorithms and data structures in C.

### Signal processing

- 🟡 📚 [Signal Processing for Communications](https://www.sp4comm.org/webversion.html) ⭐ — Free online book by Prandoni and Vetterli on DSP fundamentals.

### Developer tools

- 🟡 🛠️ [Rerun](https://rerun.io/) — SDK and viewer for logging and visualising time-series, sensor and robotics data.
- 🟡 🛠️ [Scilab with Xcos](https://www.scilab.org/) — Open-source MATLAB alternative; Xcos adds Simulink-like electrical system modelling.

### Git & collaboration

- 🟢 📖 [Beginner's guide to contributing to a GitHub project](https://akrabat.com/the-beginners-guide-to-contributing-to-a-github-project/) — Fork, branch, commit and pull-request workflow explained step by step.

### Coding challenges

- ⚪ 🌐 [HackerRank](https://www.hackerrank.com/) — Coding challenges and interview preparation in many languages.
- ⚪ 🌐 [LeetCode](https://leetcode.com/) — Algorithm and data-structure problems, widely used for interview practice.
- ⚪ 🌐 [run.codes](https://run.codes/) `PT` — Online judge used by Brazilian universities (USP and others) for programming assignments.

**[⬆ back to contents](#contents)**

## 🕵️ Hardware Security & Reverse Engineering

*Reverse engineering, car hacking, tools, CTFs, training and conferences.*

### Reverse engineering

- 🟢 📖 [A primer guide to reverse engineering (Purism)](https://puri.sm/posts/primer-to-reverse-engineering/) — Firmware and hardware RE approach for beginners.
- 🟢 📺 [Beginner reverse engineering part 1: finding main()](https://www.youtube.com/watch?v=tWSa1L5L394) — Intro video on locating main in a stripped binary.
- 🟡 📺 [Dr Josh Stroschein (YouTube)](https://www.youtube.com/channel/UCI8zwug_Lv4_-KPT62oeDUA) — Malware analysis and reverse engineering lessons.
- 🟡 ✍️ [Hack The World (Juan Carlos Jimenez)](https://jcjc-dev.com/) ⭐ — Hardware hacking series: UART, JTAG, firmware extraction on real devices.
- 🔴 📖 [Hacking the PIC 18F1320 (bunnie)](https://www.bunniestudios.com/blog/?page_id=40) — Classic write-up on breaking PIC code protection.
- 🔴 ✍️ [Ken Shirriff's blog](http://www.righto.com/) ⭐ — Deep reverse engineering of chips, vintage computers and hardware.
- 🔴 🌐 [Pentax Hack](http://www.pentax-hack.info/index.html) — Community reverse engineering of Pentax camera firmware.
- 🟢 📖 [What are disassemblers? (CTF 101)](https://ctf101.org/reverse-engineering/what-are-disassemblers/) — Intro to disassemblers and decompilers for reverse engineering.

### Car & vehicle hacking

- 🟡 📺 [CAN bus reverse engineering (video)](https://www.youtube.com/watch?v=zwNJocB-y1Y) — Walk-through of identifying signals in captured CAN traffic.
- 🟡 📖 [CAN bus reverse engineering with Arduino and iOS](https://medium.com/@alexandreblin/can-bus-reverse-engineering-with-arduino-and-ios-5627f2b1709a) — Case study decoding a car's CAN messages to build a custom app.
- 🟡 📖 [CAN bus sniffer – reverse engineer vehicle data (CSS Electronics)](https://www.csselectronics.com/pages/can-bus-sniffer-reverse-engineering) — Using SavvyCAN and Wireshark to decode unknown CAN data.
- 🟢 📖 [CAN Hacking: Introductions (Hackaday)](https://hackaday.com/2013/10/21/can-hacking-introductions/) — Hackaday series intro to sniffing and injecting CAN traffic.
- 🟡 🛠️ [canDrive](https://github.com/adamtheone/canDrive) — Tools and hardware for hacking your car's CAN bus.
- 🟢 📖 [Car Hacking Village – Getting started](https://www.carhackingvillage.com/getting-started) — Starting point for automotive security research: tools, CAN basics and community.
- 🟢 📖 [How to hack a car – a quick crash course (freeCodeCamp)](https://www.freecodecamp.org/news/hacking-cars-a-guide-tutorial-on-how-to-hack-a-car-5eafcfbbb7ec/) — Hands-on intro with ICSim, can-utils and replay attacks.
- 🔴 🌐 [Jeremy Daily – heavy-vehicle cybersecurity](https://www.engr.colostate.edu/se/jeremy-daily/) — Research on truck networks, J1939 forensics and heavy-vehicle security.
- 🟡 💬 [Open Garages](https://github.com/opengarages) — Community for vehicle research (home of ICSim and other tools).
- 🟡 📚 [The Car Hacker's Handbook (Craig Smith)](https://nostarch.com/carhacking) ⭐ — CAN, diagnostics, ECU reverse engineering and vehicle security testing. ISBN 9781593277031.

### Tools

- 🟡 🛠️ [binwalk](https://github.com/ReFirmLabs/binwalk) — Firmware analysis and extraction tool.
- 🔴 🛠️ [ChipWhisperer](https://github.com/newaetech/chipwhisperer) — Side-channel power analysis and fault injection toolchain.
- 🔴 🛠️ [F2MC-16L disassembler (Coolfactor)](https://www.coolfactor.org/project/f2mc-16l/) — Disassembler for Fujitsu F2MC-16L MCUs found in automotive ECUs.
- 🟡 🛠️ [Flipper Zero firmware](https://github.com/flipperdevices/flipperzero-firmware) — Firmware of the Flipper Zero multi-tool.
- 🔴 🛠️ [Ghidra](https://github.com/NationalSecurityAgency/ghidra) ⭐ — NSA's open-source reverse-engineering suite with decompiler.
- 🔴 🛠️ [Glasgow Interface Explorer](https://github.com/GlasgowEmbedded/glasgow) — FPGA-based multi-tool for digital interfaces.
- 🟡 🛠️ [ImHex](https://github.com/WerWolv/ImHex) — Hex editor for reverse engineers with pattern language and data inspectors.
- 🔴 📦 [INFILTRATE 2019 Ghidra demo materials](https://github.com/0xAlexei/INFILTRATE2019) — Scripts and demos accompanying the Mastering Ghidra talk.
- 🔴 🛠️ [Proxmark3 (Iceman)](https://github.com/RfidResearchGroup/proxmark3) — RFID/NFC research tool firmware and client.
- 🔴 📺 [Three Heads are Better Than One: Mastering Ghidra](https://vimeo.com/335158460) — INFILTRATE 2019 talk on scripting and extending Ghidra.

### CTFs & wargames

- 🟡 🌐 [Crackmes.one](https://crackmes.one/) — Reverse-engineering challenges uploaded by the community.
- 🟢 📖 [CTF Field Guide: Find a CTF (Trail of Bits)](https://trailofbits.github.io/ctf/intro/find.html) — How to find and approach capture-the-flag competitions.
- 🔴 🌐 [Legitimate Business Syndicate](https://legitbs.net/) — Former DEF CON CTF organisers; archives of their challenges.
- 🟡 🌐 [Microcorruption](https://microcorruption.com/) ⭐ — Embedded security CTF exploiting a simulated MSP430 lock.
- 🟡 🌐 [NSA Codebreaker Challenge](https://nsa-codebreaker.org/resources) — Annual NSA challenge with reverse-engineering and exploitation tasks; resources page included.
- 🟢 🌐 [OverTheWire Wargames](https://overthewire.org/wargames/) ⭐ — Classic progressive wargames to learn Linux and security.

### Training platforms

- 🟡 🎓 [CodeRed (EC-Council)](https://codered.eccouncil.org/) — Cybersecurity courses (some free).
- 🟡 🌐 [Hack The Box](https://www.hackthebox.com/) — Hacking labs and training paths.
- 🟡 🎓 [Metasploit Unleashed](https://www.offsec.com/metasploit-unleashed/) — Free OffSec course on the Metasploit framework.
- 🟡 📖 [Obtaining the OSCP in 2022 (West Side Electronics)](https://westsideelectronics.com/obtaining-the-oscp-in-2022/) — Experience report on preparing for the OSCP exam.
- 🟢 🌐 [TryHackMe](https://tryhackme.com/) — Guided, browser-based cybersecurity labs.

### References & databases

- 🟡 🌐 [HackTricks](https://book.hacktricks.wiki/) ⭐ — Huge collection of pentesting and hardware/IoT hacking techniques.
- 🔴 🌐 [SCADAhacker](https://scadahacker.com/) — ICS/SCADA security resources and research.
- 🟡 🌐 [SecurityVulnerability.io](https://securityvulnerability.io/) — Searchable vulnerability (CVE) database with exploit context.

### Conferences

- ⚪ 🎪 [DEF CON](https://defcon.org/) — The largest hacking conference, with hardware and car hacking villages.
- 🔴 🎪 [hardwear.io](https://hardwear.io/) — Hardware security conference and trainings.

**[⬆ back to contents](#contents)**

## 🚀 Open Hardware Projects

*Open projects to learn from, from robots and instruments to satellites.*

### Automation, manufacturing & robotics

- 🟢 📖 [Arduino smart hydroponic modular system](https://www.instructables.com/Arduino-Controlled-Smart-Hydroponic-Modular-System/) — Step-by-step hydroponics controller build.
- 🔴 📦 [ArduPilot](https://github.com/ArduPilot/ardupilot) — Autopilot for drones, planes, rovers and boats.
- 🟡 📖 [AwReflow – open-source reflow oven controller](https://andybrown.me.uk/2014/05/11/awreflow/) — Cortex-M0 reflow controller with TFT display.
- 🟡 🌐 [FarmBot](https://farm.bot/pages/open-source) — Automated gardening machine to grow vegetables.
- 🟡 🌐 [Gearotons M17](https://github.com/tomrodinger/servomotor) — Integrated NEMA 17 servo motor with driver, motion controller and encoder.
- 🔴 🌐 [Hacker Fab](https://docs.hackerfab.org/home) — Nanofabrication tools for making integrated circuits.
- 🟡 🌐 [JPL Open Source Rover](https://github.com/nasa-jpl/open-source-rover) — A six wheeled, build-it-yourself, open-source rover.
- 🔴 📦 [Klipper](https://github.com/Klipper3d/klipper) — 3D printer firmware splitting motion planning to a host computer.
- 🔴 🌐 [Machines that Make (MIT CBA)](https://mtm.cba.mit.edu/) — MIT Center for Bits and Atoms project on modular, open digital-fabrication machines and their control systems.
- 🟡 🌐 [Mekanika](https://www.mekanika.io/) — Open-source CNC machines and tools for makers.
- 🟡 🌐 [Millennium Machines](https://www.millennium-machines.com/) — A project dedicated to designing desktop CNC mills.
- 🟡 🌐 [Open Source Ecology](https://www.opensourceecology.org/) — Open-source designs for industrial machines.
- 🟡 📦 [OpenPnP](https://github.com/openpnp/openpnp) — Open-source pick-and-place machine software.
- 🟡 🌐 [Opulo](https://docs.opulo.io/) — Open-source desktop pick-and-place machine (LumenPnP).
- 🟡 🌐 [Precious Plastic](https://www.preciousplastic.com/) — Tools to make plastic recycling as simple as possible.
- 🔴 📦 [PX4 Autopilot](https://github.com/PX4/PX4-Autopilot) — Professional open-source flight control stack.
- 🟡 🌐 [RepRap](https://reprap.org/wiki/RepRap) — Humanity's first general-purpose, self-replicating manufacturing machine.
- 🟡 🌐 [SO-ARM 102](https://github.com/roboninecom/SO-ARM-102) — 3D-printable leader-follower robotic arm with a parallel gripper, open CAD files, a bill of materials, and assembly instructions.
- 🟡 🌐 [VORON Design](https://www.vorondesign.com/) — No-compromise 3D printer designs.
- 🟢 🌐 [WikiHouse](https://www.wikihouse.cc/) — Open-source, digitally fabricated housing system.

### Motor control

- 🔴 ✍️ [Benjamin Vedder (vedder.se)](http://vedder.se/) ⭐ — Blog of the VESC author: motor control, FOC and robotics.

### Scientific & test instruments

- 🔴 🌐 [Biohack Academy](https://assets.waag.org/biohackacademy) — Biotechnological hardware such as an incubator, thermocycler, centrifuge, microscope, etc.
- 🔴 🌐 [GaudiLab](http://www.gaudi.ch/GaudiLabs/?page_id=19) — Hardware projects for biology laboratories.
- 🔴 📦 [HackRF Pro](https://github.com/greatscottgadgets/hackrf-pro) — Upgraded version of the HackRF One, a low-cost software-defined radio.
- 🔴 📦 [LibreVNA](https://github.com/jankae/LibreVNA) — A vector network analyzer capable of measurements up to 6 GHz.
- 🔴 🌐 [mesoSPIM](http://mesospim.org/) — Light-sheet microscopes for imaging in cleared tissue.
- 🟡 📘 [Open Bench Logic Sniffer (Dangerous Prototypes)](http://dangerousprototypes.com/docs/Open_Bench_Logic_Sniffer) — Open hardware logic analyzer based on the SUMP design.
- 🔴 🌐 [Open Gamma Detector](https://github.com/Open-Gamma-Project/Open-Gamma-Detector) — Hackable, low-cost gamma-ray spectrometer.
- 🔴 🌐 [OpenBCI](https://openbci.com/) — Open-source brain-computer interface hardware.
- 🟡 🌐 [OpenEEW](https://openeew.com/) ⭐ — Open-source earthquake early-warning sensors and software.
- 🔴 🌐 [OpenFlexure](https://openflexure.org/) — 3D-printed microscope with a precise mechanical stage.
- 🔴 🌐 [OpenSPIM](https://openspim.org/) — Open-access platform for three-dimensional (3D) microscopy.
- 🔴 🌐 [openUC2](https://github.com/openUC2/UC2-GIT) — Modular microscopy toolbox.
- 🔴 📦 [pic0rick](https://github.com/kelu124/pic0rick/) — A Raspberry Pi Pico platform for pulse-echo ultrasound imaging hardware.
- 🔴 🌐 [SafeCast](https://safecast.org/) — Environmental measurements for the public domain.
- 🔴 🌐 [SUMP FPGA logic analyzer](https://www.sump.org/projects/analyzer/) — Classic open FPGA-based logic analyzer project.

### Consumer devices

- 🟡 📦 [A200S V3 (CircuitMaker)](https://circuitmaker.com/Projects/Details/Euan-Mutch/A200S-V3) — Complete open project published on CircuitMaker with schematic and PCB.
- 🟡 📖 [Building a self-destructing USB drive (Interrupt Labs)](https://interruptlabs.ca/2022/07/29/I-m-Building-a-Self-Destructing-USB-Drive/) — Design story of the ovrdrive project.
- 🟡 🌐 [freeDSP](https://freedsp.github.io) — Family of open audio DSP boards.
- 🟡 📘 [Head Tracker](https://headtracker.gitbook.io/head-tracker/) — Open-source head tracker for RC and FPV with BLE and PPM output.
- 🟡 🌐 [Input Labs](https://inputlabs.io) — Video game controllers featuring gyroscopic sensors.
- 🟡 🌐 [Mutable Instruments](https://mutable-instruments.net/) — Open-source Eurorack synthesizer modules, designs archived online.
- 🟡 📦 [ovrdrive](https://github.com/Machine-Hum/ovrdrive) — The open-source "exploding" USB drive.
- 🟡 🌐 [PiKVM](https://pikvm.org/) — Inexpensive DIY IP-KVM based on Raspberry Pi.
- 🟡 🌐 [PiSpot Show](https://github.com/GeiserX/PiSpot-Show) — Raspberry Pi appliance that drives HDMI displays as self-updating Wi-Fi voucher kiosks with live weather.
- 🟡 🌐 [PiSpot Watch](https://github.com/GeiserX/PiSpot-Watch) — Wrist-wearable Raspberry Pi Zero smartwatch with e-ink display that generates Wi-Fi voucher codes on demand.
- 🟡 🌐 [Ploopy](https://ploopy.co/) — 3D-printable peripherals running the QMK firmware.
- 🟡 📦 [QMK firmware](https://github.com/qmk/qmk_firmware) — Keyboard firmware for AVR and ARM controllers.
- 🟡 🌐 [SlimeVR](https://slimevr.dev) — Full-body tracking sensors for virtual reality and motion capture.
- 🟡 📦 [SmartKnob](https://github.com/scottbez1/smartknob) — Haptic input knob with BLDC motor and software-defined detents.
- 🟡 🌐 [StereoPi](https://stereopi.com/) — Open stereoscopic camera board based on Raspberry Pi Compute Module.
- 🟡 🌐 [Tiny Film Camera](https://github.com/SuveenE/tiny-film-camera) — Raspberry Pi Zero 2 W digital camera with physical controls, three selectable image filters, and a 3D-printable enclosure.
- 🟡 🌐 [Winterbloom](https://winterbloom.com) — Eurorack modules; Thea has some stellar design write-ups on her blog.

### Development boards

- 🟢 🌐 [Arduino](https://www.arduino.cc/) — Open electronics platform with boards, IDE and a huge community.
- 🔴 📦 [Artix DC-SCM (Antmicro)](https://github.com/antmicro/artix-dc-scm) — Open OCP data-center secure control module with an Artix-7 FPGA.
- 🔴 📦 [Arty MPW tester (Antmicro)](https://github.com/antmicro/arty-mpw-tester) — Fan-out board for testing Caravel MPW chips with an Arty FPGA.
- 🔴 📦 [BaseJump motherboards](https://github.com/bespoke-silicon-group/bsg_motherboards) — Open motherboards for BaseJump hardware accelerators.
- 🔴 📦 [Google Coral baseboard (Antmicro)](https://github.com/antmicro/google-coral-baseboard) — Open baseboard for the Coral i.MX8 + Edge TPU module.
- 🔴 📦 [LPDDR5 testbed (Antmicro)](https://github.com/antmicro/lpddr5-testbed) — Open test board for LPDDR5 memory.
- 🟡 📦 [nRF52840 ProMicro](https://github.com/sasodoma/nrf52840-promicro) — A Nordic nRF52840-based development board in the form factor of the Arduino Pro Micro.
- 🟡 📦 [Opendous](https://github.com/opendous) — Open USB development boards based on LUFA.
- 🟡 📦 [OpenMV](https://github.com/openmv/openmv) — Low-cost machine vision camera platform programmable in MicroPython.
- 🔴 📦 [Parallella hardware](https://github.com/parallella/parallella-hw) — Open board designs from Adapteva's Parallella project.
- 🔴 📦 [Scalenode CM4 baseboard (Antmicro)](https://github.com/antmicro/scalenode-cm4-baseboard) — Open baseboard for the Raspberry Pi Compute Module 4.
- 🔴 📦 [SO-DIMM DDR5 tester (Antmicro)](https://github.com/antmicro/sodimm-ddr5-tester) — Open test board for DDR5 SO-DIMM modules.

### Vehicle telematics

- 🟡 📘 [AutoPi documentation](https://docs.autopi.io/) — Docs for the AutoPi telematics dongle (CAN, OBD-II, cloud).
- 🟡 📘 [Open Vehicles Monitoring System (OVMS)](https://docs.openvehicles.com/en/latest/) — Open-source vehicle telematics module and firmware, especially for EVs.

### Space

- 🔴 📦 [AcubeSAT (GitLab)](https://gitlab.com/acubesat) — Fully open-source CubeSat: hardware, firmware and docs.
- ⚪ 🌐 [ISS National Laboratory](https://www.issnationallab.org/) — Research opportunities on the International Space Station.
- 🟡 🌐 [SpaceDot](https://spacedot.gr/) — Open-source student space team at AUTh (Greece).

### Retro computing & cool hacks

- 🔴 📖 [Floppy Emu technology design (Big Mess o' Wires)](http://www.bigmessowires.com/floppy-emu-tech-design/) — Deep design write-up of a vintage Mac floppy emulator.
- 🔴 🌐 [Kerberos – C64/C128 MIDI interface](https://frank-buss.de/kerberos/) — Open hardware MIDI and flash cartridge for Commodore computers.
- 🔴 🌐 [Parallella sampler (Frank Buss)](https://frank-buss.de/parallella/sampler/) — FPGA-based sampler project on the Parallella board.

### Maker & Fab Academy docs

- 🟡 📘 [Jim Hart – Fab Academy](https://fabacademy.org/2020/labs/lccc/students/jim-hart/) — Documented Fab Academy assignments: electronics design, production and programming.
- 🟡 📘 [Kimura – Fab Academy (Insper)](http://fabacademy.org/2021/labs/insper/students/almir-kimurajunior/) `PT` — Brazilian Fab Academy student documentation.
- 🟢 🌐 [Robotica DIY](https://roboticadiy.com/) — DIY robotics tutorials with Arduino.

**[⬆ back to contents](#contents)**

## 📣 Blogs, Channels & Communities

*Blogs, YouTube channels, podcasts, forums, news, platforms, events and other lists.*

### Blogs

- ⚪ ✍️ [Bald Engineer](https://www.baldengineer.com) — Project logs, tutorials and articles about electronics and embedded software by James Lewis.
- 🔴 ✍️ [Big Mess o' Wires](https://www.bigmessowires.com/) — Steve Chamberlin's retro-computing and electronics projects.
- 🟡 ✍️ [Bri's world](http://www.aaabbb.de/index_en.php) `DE` — Electronics and programming projects (German/English).
- 🔴 ✍️ [bunnie's blog](https://www.bunniestudios.com) — Andrew 'Bunnie' Huang covers hardware hacking, open hardware, manufacturing and more.
- 🟡 ✍️ [Dangerous Prototypes](http://dangerousprototypes.com/blog/) — Open source hardware projects and app note round-ups.
- 🟡 ✍️ [EE & CS blog](https://eeandcs.blogspot.com/) — Electronics and computer science notes.
- ⚪ ✍️ [Hackaday](https://hackaday.com) ⭐ — Probably the most popular blog covering electronics and hardware hacking with a whole staff of writers.
- 🔴 ✍️ [Interrupt Labs](https://interruptlabs.ca/index.html) — Hardware security and embedded projects blog.
- 🟡 ✍️ [Jay Carlson](https://jaycarlson.net/) ⭐ — In-depth MCU and embedded Linux comparisons and design guides.
- 🟡 ✍️ [Jet Holt](https://jetholt.com/) — Personal electronics and engineering blog.
- ⚪ ✍️ [N-O-D-E](https://n-o-d-e.net/) — Blog about DIY electronics, hardware, and technology.
- ⚪ ✍️ [OminiPCB Blog](https://ominipcb.com/blog) — Articles covering PCB design, manufacturing, PCBA, EMS, DFM, component sourcing, and electronics engineering.
- 🟡 ✍️ [Open4Tech](https://open4tech.com/) — Embedded systems articles on protocols, MCUs and firmware concepts.
- ⚪ ✍️ [Rheingold Heavy](https://rheingoldheavy.com) — More project logs, tutorials and articles about electronics and embedded software, these ones by Dan Hienzsch.
- 🟡 ✍️ [Steve Friedl's Unixwiz.net](http://www.unixwiz.net/) — Long-lived tech tips on Unix, networking and security.
- 🟡 ✍️ [Syonyk's Project Blog](https://www.sevarg.net/) — Hardware projects, e-bikes, solar and electronics repairs.
- 🟡 ✍️ [Thomas Fischl (fischl.de)](https://www.fischl.de/) — Author of USBasp and other AVR and USB tools.
- 🟡 ✍️ [West Side Electronics](https://westsideelectronics.com/) — Embedded and security blog with STM32 and OSCP write-ups.

### YouTube channels

- ⚪ 📺 [Afrotechmods](https://www.youtube.com/user/afrotechmods) — Tutorials on electronics projects, often suitable for beginners as well.
- ⚪ 📺 [Andreas Spiess](https://www.youtube.com/channel/UCu7_D0o48KbfhpEohoP7YSQ) — Projects and comparison of electronic devices.
- 🟢 📺 [Ben Eater](https://www.youtube.com/playlist?list=PLowKtXNTBypGqImE405J2565dvjafglHU) ⭐ — Series of videos on building an 8-bit computer on breadboards with excellent explanations of all the sub-circuits.
- ⚪ 📺 [BigClive](http://bigclive.com) — YouTube channel about teardowns (including dangerous products), circuit reverse-engineering and tutorials.
- ⚪ 📺 [EEVblog](https://www.youtube.com/user/EEVblog) — One of the earliest and most successful YouTube channels where Dave Jones does teardowns, tutorials and more.
- ⚪ 📺 [ElectroBOOM](https://www.youtube.com/user/msadaghd) — YouTube channel that debunks and explains EE topics with a lot of comedy thrown in.
- ⚪ 📺 [GreatScott!](https://www.youtube.com/user/greatscottlab) — Electronics tutorials, projects and how to's.
- ⚪ 📺 [Jeremy Blum](https://www.youtube.com/user/sciguy14) — Arduino tutorial series and projects.
- ⚪ 📺 [Julian Ilett](https://www.youtube.com/user/julius256) — Experiments with cheap electronic modules to see what is useful.
- ⚪ 📺 [Micah Scott](https://www.youtube.com/user/micahjd) — Video logs of reverse engineering and repurposing consumer electronics.
- ⚪ 📺 [MikesElectricStuff](https://www.youtube.com/channel/UCcs0ZkP_as4PpHDhFcmCHyA) — Teardowns, large lighting projects, xrays and more.
- ⚪ 📺 [Mr. Carlson's Lab](https://www.youtube.com/user/MrCarlsonsLab) — Teardowns, repairs and restorations with an emphasis on classic electronics gear.
- 🟡 📺 [Phil's Lab](https://www.youtube.com/c/PhilS94) ⭐ — Analog and digital electronics design, PCB design, control systems, digital signal processing, STM32, KiCad, RF, etc.
- ⚪ 📺 [Proto G](https://www.youtube.com/user/garofalo42) — Electronics projects channel.
- 🟡 📺 [Robert Feranec](https://www.youtube.com/user/matarofe) ⭐ — 100+ Hardware design tips and tricks. Videos about Schematic design and PCB layout.
- ⚪ 📺 [Strange Parts](https://strangeparts.com) — YouTube channel about electronics, manufacturing, making, world travel, living in and making things in China.
- ⚪ 📺 [The Signal Path](https://www.youtube.com/user/TheSignalPathBlog) — Very in depth teardowns, repairs and reviews of lab equipment and prototyping products.
- 🟡 📺 [w2aew](https://www.youtube.com/channel/UCiqd3GLTluk2s_IBt7p_LjA) ⭐ — Excellent tutorials about basic and complex analog hardware.

### Podcasts

- ⚪ 🎙️ [Embedded.fm](https://embedded.fm/) — Christopher and Elecia White discuss embedded systems development and much more, often with guests.
- ⚪ 🎙️ [Internet of Things](https://iotpodcast.com/) — Hosted by Stacey Higginbotham they discuss IoT topics and news.
- ⚪ 🎙️ [MacroFab Engineering Podcast](https://macrofab.com/blog/podcast/) — Weekly podcast where Parker and Stephen from MacroFab discuss EE topics and industry news.
- ⚪ 🎙️ [Programming Electronics Academy Podcast](https://programmingelectronics.com/oshpodcast/) — Podcast focused on how to program embedded systems.
- ⚪ 🎙️ [The Amp Hour](https://theamphour.com/) — Off-the-cuff chat about electronics with Chris Gammel and Dave Jones (EEVBlog), often with guests.
- ⚪ 🎙️ [The Engineering Commons Podcast](http://theengineeringcommons.com/) — Covers general engineering topics from mechanical to electrical.
- ⚪ 🎙️ [The Spark Gap Podcast](http://thesparkgap.net) — Covers a specific EE topic each episode, sometimes with guests.

### Forums & Q&A

- ⚪ 💬 [EEVBlog beginners forum](https://www.eevblog.com/forum/beginners/) — Good place for beginner questions, other sub-forums on EEVblog should be suitable for questions on more advanced topics.
- ⚪ 💬 [EEVBlog forum](https://www.eevblog.com/forum/) ⭐ — Probably the largest and most active forum to discuss Electronic Engineering topics.
- ⚪ 💬 [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) ⭐ — Q&A site for electronics design questions.
- ⚪ 💬 [EmbDev.net](https://embdev.net/) — Forum for embedded development (English sister of mikrocontroller.net).
- ⚪ 💬 [r/arduino](https://www.reddit.com/r/arduino/) — A place for any Arduino discussion.
- ⚪ 💬 [r/ArduinoProjects](https://www.reddit.com/r/ArduinoProjects/) — Show your Arduino projects and see others.
- ⚪ 💬 [r/AskElectronics](https://www.reddit.com/r/AskElectronics/) — Subreddit for help with electronics questions.
- ⚪ 💬 [r/ECE](https://www.reddit.com/r/ECE/) — Discussion of all things related to electrical and computer engineering.
- ⚪ 💬 [r/ElectricalEngineering](https://www.reddit.com//r/ElectricalEngineering/) — Subreddit for electrical engineering.
- ⚪ 💬 [r/electronic_circuits](https://www.reddit.com/r/electronic_circuits/) — Subreddit for discussing circuit diagrams and schematics.
- ⚪ 💬 [r/electronics](https://www.reddit.com/r/electronics/) — One of the two most active subreddits for EE topics, with r/ECE.

### News & magazines

- ⚪ 🌐 [Circuit Cellar](https://circuitcellar.com/) — Magazine on MCUs, embedded systems and EE projects.
- ⚪ 🌐 [EDN Network](https://www.edn.com/) — Electronics design news and technical articles.
- ⚪ 🌐 [EEWeb](https://www.eeweb.com/) — Electrical engineering news and resources.
- ⚪ 🌐 [Electronics Weekly](https://www.electronicsweekly.com/) — Industry news on business, design, products and components.
- ⚪ 🌐 [Embedded.com](https://www.embedded.com/) — Embedded systems news and technical articles.
- ⚪ 🌐 [Medical Design Briefs](https://www.medicaldesignbriefs.com/) — News and articles on medical-device engineering.
- ⚪ 🌐 [Microwaves & RF](http://www.mwrf.com/) — News related to microelectronics and RF.
- ⚪ 🌐 [PCB Today](https://ominipcb.com/pcb-today) — PCB industry intelligence covering manufacturing, electronics supply chains, technology developments, and market trends.
- ⚪ 🌐 [Planet Analog](https://www.planetanalog.com/) — Analog design articles and columns from industry experts.

### Project-sharing platforms

- ⚪ 💬 [BoardRepo](https://boardrepo.com) — Share KiCad and Altium projects as a link, with schematics, PCB views, BOM, and gerbers rendered in the browser.
- ⚪ 💬 [CADLAB](https://cadlab.io/) — Another Git-based project hosting and collaboration platform for hardware development.
- ⚪ 💬 [Electronics Projects Hub](https://electronicsprojectshub.com/) — Small site with electronics projects.
- ⚪ 💬 [Eyrie](https://eyrie.io) — For viewing Eagle and KiCad designs online.
- ⚪ 💬 [Hackaday.io](https://hackaday.io) — Social site for sharing projects from the popular blog.
- ⚪ 💬 [Hackster.io](https://www.hackster.io/) — Community for learning hardware and sharing projects, organised by platform and topic.
- ⚪ 💬 [Instructables](https://www.instructables.com/) — A social site for sharing projects. Filter for "circuits" for more electronics related projects.
- ⚪ 💬 [InventHub](https://inventhub.io/) — Git-based project hosting and collaboration platform for hardware development.
- ⚪ 💬 [Kitspace](https://kitspace.org) — Open-source project-sharing site that helps you buy parts and rebuild projects.
- ⚪ 💬 [Open Hardware Observatory](https://en.oho.wiki/wiki/Home) — Free blueprints for sustainable open hardware.
- ⚪ 💬 [Open Hardware Repository](https://ohwr.org/about) — For electronics designers at experimental physics facilities to collaborate on open hardware designs.
- ⚪ 💬 [Open Life Science](https://openlifesci.org/) — Program to make Open Science ambassadors in research.
- ⚪ 💬 [Openhardware.io](https://www.openhardware.io/about) — Tracking amazing open hardware projects.
- ⚪ 💬 [Openhardware.science](https://openhardware.science/) — Gathering for Open Science Hardware (GOSH) community.
- ⚪ 💬 [OSHWLab](https://oshwlab.com/) — EasyEDA open hardware community: thousands of public schematics and PCBs you can open, clone and order.
- ⚪ 💬 [Thingiverse](https://www.thingiverse.com/) — A platform for sharing and contributing to design hardware for 3D printing, laser cutting and CNC milling.
- ⚪ 💬 [WikiFactory](https://wikifactory.com/) — A project hosting and collaboration platform for product development. Filter for "electronics" for more electronics related projects.

### Events & conferences

- ⚪ 🎪 [FOSDEM](https://fosdem.org) — Annual open source event in Brussels.
- ⚪ 🎪 [Hackaday Supercon](https://hackaday.io/superconference/) — Annual conference on hardware hacking and deep-dive technical workshops.
- ⚪ 🎪 [KiCon](https://kicon.kicad.org/) — Annual conferences about KiCad open source EDA organized in different regions.
- ⚪ 🎪 [Latch-Up](https://fossi-foundation.org/latch-up) — A three-day conference dedicated to free and open source silicon. Hosted in North America every spring.
- ⚪ 🎪 [Maker Faire](https://makerfaire.com/) — A celebration of the Maker Movement, locally organized.
- ⚪ 🎪 [Open Hardware Summit](https://oshwa.org/events/) — Annual conference on open hardware.
- ⚪ 🎪 [Open Sauce](https://opensauce.com/) — Annual science and technology convention for makers and creators.
- ⚪ 🎪 [ORConf](https://fossi-foundation.org/orconf) — Another three-day conference dedicated to free and open source silicon. Hosted in Europe every autumn.
- ⚪ 🎪 [RISC-V Summits](https://riscv.org/community/risc-v-summits/) — Annual summits organized by RISC-V International in different regions.
- ⚪ 🎪 [World RISC-V Days](https://riscv.org/world-risc-v-days/) — Synchronized global events voluntarily organized by RISC-V communities worldwide.

### People to follow

- ⚪ 📦 [Simon Monk (GitHub)](https://github.com/simonmonk) — Code for the many maker books by Simon Monk (Programming Arduino, Raspberry Pi Cookbook, Hacking Electronics).
- ⚪ 📦 [Walker / Machine-Hum (GitHub)](https://github.com/Machine-Hum) — Hardware projects by the author of the ovrdrive self-destructing USB drive.

### Other awesome lists

- ⚪ 📋 [aolofsson/awesome-opensource-hardware](https://github.com/aolofsson/awesome-opensource-hardware) — Large curated list of open-source chip and hardware design: PDKs, compilers, verification, HDL libraries and designs.
- ⚪ 📋 [Awesome KiCad Projects](https://github.com/way2pramil/awesome-kicad-projects) — Curated list of open source hardware projects whose PCBs are designed in KiCad.
- ⚪ 📋 [Awesome Lattice FPGAs](https://github.com/kelu124/awesome-latticeFPGAs) — A curated list of awesome open-source FPGA boards.
- ⚪ 📋 [Awesome Open](https://github.com/paulhendricks/awesome-open) — A list of open companies and communities.
- ⚪ 📋 [cajt/listofrobotelectronics](https://github.com/cajt/list_of_robot_electronics) — A GitHub list of resources, projects and products for robot electronics.
- ⚪ 📋 [delftopenhardware/awesome-open-hardware](https://github.com/delftopenhardware/awesome-open-hardware) — Projects, tools, talks and papers about open-source hardware (one of this list's sources).
- ⚪ 📋 [embedded-boston/awesome-embedded-systems](https://github.com/embedded-boston/awesome-embedded-systems) — Awesome list of embedded programming resources.
- ⚪ 📋 [intajay/open-electronics](https://github.com/intajay/open-electronics) — Another GitHub list: resources for Electronics Enthusiasts and Hardware Hackers.
- ⚪ 📋 [kitspace/awesome-electronics](https://github.com/kitspace/awesome-electronics) — Curated list of resources for electronic engineers and hobbyists (one of this list's sources).
- ⚪ 📋 [orbitalindex/awesome-space](https://github.com/orbitalindex/awesome-space) — Curated list of space resources; the structural inspiration for this list.
- ⚪ 📋 [PCB/EDA software list on the EEVblog forums](https://www.eevblog.com/forum/eda/pcbeda-software-list/) — A much more comprehensive list of all the software tools available.
- ⚪ 📋 [PwnKitteh/InsanelyCheapElectronics](https://github.com/PwnKitteh/InsanelyCheapElectronics) — List of cheap electronics modules from China for your projects.
- ⚪ 📋 [SergioGasquez/awesome-electronic-engineering](https://github.com/SergioGasquez/awesome-electronic-engineering) — Learning resources, PCB tools, forums and blogs for electronic engineers (one of this list's sources).
- ⚪ 📋 [TCAD Central](https://tcadcentral.com/Software.html) — List of Technology CAD (TCAD) software and resources from the maker of DEVSIM.
- ⚪ 📋 [TM90/awesome-hwd-tools](https://github.com/TM90/awesome-hwd-tools) — A curated list of hardware design tools with a focus on chip design.
- ⚪ 📋 [upb-lea/awesome-open-source-power-electronics](https://github.com/upb-lea/awesome-open-source-power-electronics) — Open source software list specialized on power electronics.
- ⚪ 📋 [Vitorian/awesome-fpga](https://github.com/Vitorian/awesome-fpga) — Awesome list of FPGA resources.

**[⬆ back to contents](#contents)**

## 🔓 Open Hardware Movement

*Talks, papers, books, guides and training about open-source hardware.*

### Talks

- 🟢 📺 [Designing Open Hardware for 21st century science](https://www.youtube.com/watch?v=Od_9yJqc098) — Presentation by Andre Maia Chagas.
- 🟢 📺 [Get your open hardware manufactured](https://www.youtube.com/watch?v=ifTaGRTPwLc) — Tips by Ian of Dangerous Prototypes.
- 🟢 📺 [How Open Hardware will Take Over the World](https://www.youtube.com/watch?v=Rfu_MKgu2Ik) — TEDx talk by Nathan Seidle.
- 🟢 📺 [On behalf of mankind: thank you for sharing!](https://www.youtube.com/watch?v=HBS8sS138GE) — TEDx talk by Jerry de Vos.
- 🟢 📺 [Open Hardware Projects to Fight COVID-19](https://www.youtube.com/watch?v=c1pwbnDAub0) — Collection video from N-O-D-E.
- 🟢 📺 [Open source and the future of hardware](https://www.youtube.com/watch?v=_EZT57dtWHM) — Talk by Neil Gershenfeld.
- 🟢 📺 [Revolution of the open hardware](https://www.youtube.com/watch?v=t56bojFAnUg) — TEDx talk by Bram Geenen.
- 🟢 📺 [Why do open hardware](https://www.youtube.com/watch?v=UYRhupdnUcY) — Talk by Limor Fried (ladyada).
- 🟢 📺 [Why open source hardware is(n't) working](https://www.youtube.com/watch?v=7ifGu22bhd4) — Presentation by David Cuartielles.

### Papers

- 🔴 📄 [Emerging Business Models for Open Source Hardware](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3331121) — Paper by Joshua M. Pearce.
- 🔴 📄 [Haves and have nots must find a better way: The case for open scientific hardware](https://doi.org/10.1371/journal.pbio.3000014) — Paper by Andre Maia Chagas.
- 🔴 📄 [Open Labware: 3-D Printing Your Own Lab Equipment](https://doi.org/10.1371/journal.pbio.1002086) — Paper by Tom Baden, Andre Maia Chagas, Greg Gage, Timothy Marzullo, Lucia L. Prieto-Godino, Thomas Euler.
- 🔴 📄 [Open-Source Hardware in Education: A Systematic Mapping Study](http://dx.doi.org/10.1109/ACCESS.2018.2881929) — Paper by Ruben Heradio, Jesus Chacon, Hector Vargas, Daniel Galan, Jacobo Saenz, Luis De La Torre, Sebastian Dormido.
- 🟢 📄 [The Bridge: Open Source Hardware (NAE)](https://www.nae.edu/174695/Fall-Bridge-on-Open-Source-Hardware) — National Academy of Engineering issue dedicated to open-source hardware.
- 🟡 📄 [Towards national policy for open source hardware research: The case of Finland](https://doi.org/10.1016/j.techfore.2020.119986) — Paper by I. T. S. Heikkinen, H. Savin, J. Partanen, J. SeppäläJ, M. Pearce.
- 🔴 📄 [What is the “Source” of Open Source Hardware?](https://doi.org/10.5334/joh.7) — Paper by Jérémy Bonvoisin, Robert Mies, Jean-François Boujut, Rainer Stark.

### Books (reference only)

- 🟢 📚 [Building Open Source Hardware (Alicia Gibb)](https://www.informit.com/store/building-open-source-hardware-diy-manufacturing-for-9780321906045) — Practical guide to designing, licensing and manufacturing open hardware.
- 🟢 📚 [Free to Make (Dale Dougherty)](https://www.northatlanticbooks.com/shop/free-to-make/) — How the maker movement is changing schools, jobs and minds.
- 🟡 📚 [Open-Source Lab (Joshua M. Pearce)](https://www.sciencedirect.com/book/9780124104624/open-source-lab) — How to build your own scientific hardware and reduce lab costs.
- 🟡 📚 [The Hardware Hacker (Andrew "bunnie" Huang)](https://nostarch.com/hardwarehacker) ⭐ — Essays on hardware manufacturing in Shenzhen, open hardware and reverse engineering.

### Podcasts & media

- 🟢 🎙️ [Command Line Heroes – Makers Unite](https://open.spotify.com/episode/1yGuG9TKvS2lkH7wgRO8YF) — Podcast episode on the maker movement.
- 🟢 🎙️ [Open source hardware is the future (podcast)](https://www.youtube.com/watch?v=m6x03I9cDpw) — Podcast episode on the future of open hardware.
- 🟢 🎙️ [Open source hardware podcast](https://www.programmingelectronics.com/category/radio-show/) — Podcast by the Programming Electronics Academy.
- 🟢 🎙️ [Physics World – global impact of open hardware](https://open.spotify.com/episode/4pjaUpl96YhjqBvjzV0K1H) — Episode on the global impact of open hardware.
- 🟢 🎙️ [Road to Open Science – open hardware](https://soundcloud.com/utrechtuniversity/r2os-a-closer-look-at-open-hardware-with-jose-urra-llanusa-and-santosh-ilamparuthi) — Episode on open hardware in the Netherlands.
- 🟢 🎙️ [Semiconductor Insiders – Open Hardware Diversity Alliance](https://semiwiki.com/podcast/podcast-ep44-open-hardware-diversity-alliance/) — Podcast episode on the Open Hardware Diversity Alliance.
- 🟢 🎙️ [The Amp Hour – Open Hardware and the Creative Economy](https://www.youtube.com/watch?v=nVVhPMAtDyk) — Podcast episode on open hardware and the creative economy.

### Guides, certification & journals

- 🔴 🌐 [HardwareX Journal](https://www.journals.elsevier.com/hardwarex) — An open-access scientific hardware journal.
- 🟢 🌐 [Open Collective](https://opencollective.com/) — Enables groups to quickly set up a collective, raise funds and manage them transparently.
- 🟢 🌐 [Open Source Guide](https://opensource.guide/) — A website created by GitHub to help people work on open source projects.
- 🟢 🌐 [Open-source hardware (Wikipedia)](https://en.wikipedia.org/wiki/Open-source_hardware) — General information about open-source hardware.
- 🟢 🌐 [OSHWA Certification](https://certification.oshwa.org/) — Provides an easy and straightforward way for producers to indicate that their products meet a uniform and well-defined standard for open-source compliance.
- 🔴 🌐 [The Journal of Open Hardware](https://openhardware.metajnl.com/) — Peer-reviewed open-access journal for open hardware research and development.

### Training programs

- 🟢 🎓 [Open Hardware Academy](https://openhardware.academy/) — Courses on developing and documenting open-source hardware.
- 🟢 🎓 [Open Hardware Makers](https://openhardware.space) — Training program teaching researchers to build and share open hardware.

**[⬆ back to contents](#contents)**

## 💼 Career & Business

*Interviews, marketing and the business side of hardware.*

### Interview preparation

- 🟡 📖 [A C Test: The 0x10 Best Questions for Would-be Embedded Programmers](https://rmbconsulting.us/publications/a-c-test-the-0x10-best-questions-for-would-be-embedded-programmers/) — Classic embedded C interview test by Nigel Jones.
- 🟡 📖 [Embedded C interview questions and answers (Aticleworld)](https://aticleworld.com/embedded-c-interview-questions-2/) — 100 Embedded C short interview questions.
- 🟡 📖 [Interview Question Breakdown: Bad C Analysis](https://embeddedartistry.com/blog/2017/06/05/interview-question-breakdown-bad-c-analysis/) — Set of interview questions based on a C problem.
- 🟡 📖 [What are some more obscure interview questions for embedded positions?](https://www.reddit.com/r/embedded/comments/bqoqpr/what_are_some_more_obscure_interview_questions/) — r/embedded thread with interesting interview questions.

### Marketing for engineers

- 🟢 📋 [Marketing for Engineers](https://github.com/goabstract/Marketing-for-Engineers) — Curated marketing resources for engineers and makers launching a product.

**[⬆ back to contents](#contents)**

## 🇧🇷 Brasil (Português)

*Recursos específicos do Brasil — fornecedores, serviços, tributação e conteúdo em português.*

### Fornecedores de componentes

- ⚪ 🏭 [Achei Componentes](https://www.acheicomponentes.com.br/) — Loja online de componentes eletrônicos.
- ⚪ 🏭 [Alta Componentes](https://altacomponentes.com.br/) — Distribuidor de componentes eletrônicos desde 1990.
- ⚪ 🏭 [Breda Conectores](https://bredaconectores.com.br/) — Distribuidor de conectores.
- ⚪ 🏭 [Eletrodex](https://www.eletrodex.com.br/) — Loja online de componentes, módulos e ferramentas.
- ⚪ 🏭 [Eletropeças](https://www.eletropecas.com/home) — Distribuidor de componentes e conectores.
- ⚪ 🏭 [Metaltex](https://www.metaltex.com.br/) — Fabricante e distribuidor de relés, chaves, motores de passo e componentes de automação.
- ⚪ 🏭 [Ponto da Eletrônica](https://www.pontodaeletronica.com.br/) — Loja de componentes eletrônicos.
- ⚪ 🏭 [Santos Dumont Componentes](https://www.santosdumontcomp.com.br/Home) — Distribuidor de componentes eletrônicos.
- ⚪ 🏭 [TMF Componentes](https://tmf.com.br/index.php) — Distribuidor de componentes eletrônicos em São Paulo.

### Painéis, etiquetas & serviços

- ⚪ 🏭 [Adespoint](http://www.adespoint.com.br/) — Materiais autoadesivos e etiquetas.
- ⚪ 🏭 [Adhezive Tech – teclado de membrana](https://www.adhezivetech.com.br/teclado-membrana) — Teclados de membrana e painéis frontais.
- ⚪ 🏭 [AfixGraf](http://www.afixgraf.com.br/) — Plaquetas de patrimônio, placas e etiquetas técnicas.
- ⚪ 🏭 [Fazan Etiquetas](https://www.fazan.ind.br/produtos-material/etiquetas-em-policarbonato/6) — Etiquetas e overlays em policarbonato.
- ⚪ 🏭 [KnowHow Interfaces](https://www.know.com.br/portfolio) — Painéis frontais em policarbonato e teclados de membrana (Piracicaba).
- ⚪ 🏭 [Soluções Mais](https://www.solucoesmais.com.br/) — Painéis frontais, etiquetas e teclados de membrana.
- ⚪ 🏭 [Stampgraf – painel frontal em policarbonato](http://www.stampgraf.com.br/produto/painel-frontal-em-policarbonato) — Serigrafia técnica industrial e painéis frontais em policarbonato.
- ⚪ 🏭 [Tecno Lacre](https://www.tecnolacre.com.br/) — Lacres de segurança e etiquetas técnicas.
- ⚪ 🏭 [Terzian](https://www.terzian.com.br/) — Etiquetas industriais e overlays gráficos.

### NCM & importação

- ⚪ 🛠️ [Consulta de NCM (FreeNFe)](https://www.freenfe.com.br/consulta-ncm/) — Busca de códigos NCM para classificação fiscal de produtos.
- ⚪ 🛠️ [Consulta NCM (Portal Único Siscomex)](https://portalunico.siscomex.gov.br/classif/) — Consulta oficial do governo para classificação NCM.

### Comunidades & conteúdo

- ⚪ 🌐 [Embarcados](https://embarcados.com.br/) ⭐ — Maior comunidade brasileira de sistemas embarcados: artigos, webinars e eventos.

### Conteúdo em português (todas as seções)

- 🟡 🎓 [Filtros – Prof. Petry (CEFET)](https://professorpetry.com.br/Ensino/Repositorio/Docencia_CEFET/PI-1/2011_1/) — *Fundamentals & Learning › University course archives*
- 🟡 📖 [Sinais de encoder incremental: HTL ou TTL (POSITAL)](https://www.posital.com/pt/produtos/interface-de-comunicacao/incremental/incremental-encoder.php) — *Components & Materials › Sensors & encoders*
- 🟡 📖 [Introdução à safira óptica](https://chineselens.com/pt/introduction-to-optical-sapphire/) — *Components & Materials › Optics*
- 🟢 📄 [Catálogo de motores de passo (Kalatec)](https://www.kalatec.com.br/wp-content/uploads/2019/09/Cat%C3%A1logo_Motores-de-Passo_Kalatec_08.2018.pdf) — *Circuit Design & Simulation › Motors & motion control*
- ⚪ 🏭 [Essentra Components (Brasil)](http://www.essentracomponents.com.br/) — *Mechanical & Enclosures › Enclosures & mechanical parts*
- 🟡 📖 [Convertendo ST-Link em J-Link (Embarcados)](https://embarcados.com.br/convertendo-st-link-em-um-j-link/) — *Microcontrollers & Firmware › Debug & programming tools*
- 🟢 📖 [O que é SOLID](https://medium.com/desenvolvendo-com-paixao/o-que-%C3%A9-solid-o-guia-completo-para-voc%C3%AA-entender-os-5-princ%C3%ADpios-da-poo-2b937b3fc530) — *Software & Tools › Design patterns & architecture*
- 🟡 🌐 [Projeto de Algoritmos em C (IME-USP)](https://www.ime.usp.br/~pf/algorithms/) — *Software & Tools › Algorithms & data structures*
- ⚪ 🌐 [run.codes](https://run.codes/) — *Software & Tools › Coding challenges*
- 🟡 📘 [Kimura – Fab Academy (Insper)](http://fabacademy.org/2021/labs/insper/students/almir-kimurajunior/) — *Open Hardware Projects › Maker & Fab Academy docs*

**[⬆ back to contents](#contents)**

## Stats

| Layer | Entries | ⭐ |
|---|---:|---:|
| 🧭 Fundamentals & Learning | 46 | 7 |
| 🔩 Components & Materials | 18 | 4 |
| 📐 Circuit Design & Simulation | 39 | 1 |
| 🟩 PCB Design & EDA | 63 | 3 |
| ⚙️ Mechanical & Enclosures | 14 | 0 |
| 🏭 Manufacturing & Sourcing | 26 | 1 |
| 🔬 Test, Measurement & Compliance | 32 | 4 |
| 🧮 FPGA, CPLD & Chip Design | 75 | 1 |
| 🧠 Microcontrollers & Firmware | 48 | 4 |
| 🔌 Buses & Protocols | 50 | 9 |
| 🐧 RTOS, Embedded Linux & Drivers | 15 | 4 |
| 💻 Software & Tools | 28 | 4 |
| 🕵️ Hardware Security & Reverse Engineering | 44 | 7 |
| 🚀 Open Hardware Projects | 76 | 2 |
| 📣 Blogs, Channels & Communities | 109 | 8 |
| 🔓 Open Hardware Movement | 35 | 1 |
| 💼 Career & Business | 5 | 0 |
| 🇧🇷 Brasil (Português) | 21 | 1 |
| **Total** | **744** | **61** |

## Contributing

Suggestions are welcome. The easiest way is the **[Suggest a resource](https://github.com/lluchiari/awesome-hw-stack/issues/new?template=suggest-resource.yml)** form: a bot turns it into a pull request, CI checks it, and a maintainer reviews it before merge. To edit the YAML directly, see [CONTRIBUTING.md](CONTRIBUTING.md). Maintainers: [docs/SETUP.md](docs/SETUP.md).

## Acknowledgements

Parts of this list were merged from these lists, used under their licenses:

- [kitspace/awesome-electronics](https://github.com/kitspace/awesome-electronics) (CC0-1.0)
- [delftopenhardware/awesome-open-hardware](https://github.com/delftopenhardware/awesome-open-hardware) (CC0-1.0)
- [SergioGasquez/awesome-electronic-engineering](https://github.com/SergioGasquez/awesome-electronic-engineering) (CC0-1.0)
- [aolofsson/awesome-opensource-hardware](https://github.com/aolofsson/awesome-opensource-hardware) (MIT; links only, descriptions rewritten)

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

The list content is dedicated to the public domain under [CC0 1.0](LICENSE). The scripts in [`scripts/`](scripts/) and the website in [`site/`](site/) are under the [MIT License](scripts/LICENSE). Linked resources belong to their respective owners. Books are listed as references with official links only.
