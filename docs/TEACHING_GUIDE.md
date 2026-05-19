# Teaching Guide

## Overview

This guide supports instructors who want to use **NeuSpecKit** as a compact computational module for teaching neutron activation, neutron spectrum unfolding, and ill-posed inverse problems.

The module is designed around an inquiry sequence:

> Context → Modeling → Computation → Validation → Reflection

Students begin with an indirect-measurement scenario, construct activation equations from nuclear data and experimental parameters, perform spectrum unfolding, and reflect on the model dependence of physical inference.

## Learning objectives

After completing the module, students should be able to:

1. Explain why neutron spectra often require indirect measurement.
2. Relate activation-product activity to neutron flux, reaction cross section, irradiation time, cooling time, and decay constant.
3. Interpret neutron reaction cross-section curves and identify threshold behavior.
4. Build a response-matrix representation of neutron activation equations.
5. Explain why spectrum unfolding from activation products is an ill-posed inverse problem.
6. Compare unfolded spectra generated from different energy-group structures.
7. Discuss the role of prior spectra, model assumptions, and physical judgment in scientific inference.

## Suggested audience

The teaching module is suitable for:

- upper-division undergraduate physics students;
- nuclear engineering students;
- advanced laboratory or computational physics courses;
- students who have studied introductory modern physics or nuclear physics.

## Suggested schedule: 3-hour implementation

| Time | Activity | Main concept |
|---|---|---|
| 0:00–0:40 | Instructor introduction to activity, half-life, neutron activation, and radiation detection | Neutron activation physics |
| 0:40–0:50 | Guided access to nuclear reaction databases | Nuclear data literacy |
| 0:50–1:00 | Break and discussion | Reflection |
| 1:00–1:10 | Use Neutron Station and Cross Section Plot | Indirect evidence and cross sections |
| 1:10–1:20 | Complete activation material and activity table | Experimental modeling |
| 1:20–1:40 | Generate activation-equation coefficient files | Matrix representation |
| 1:40–1:50 | Break and discussion | Reflection |
| 1:50–2:10 | Perform neutron spectrum unfolding | Ill-posed inverse problem |
| 2:10–2:30 | Compare 60-group and 113-group spectra | Discretization and model dependence |
| 2:30–2:50 | Instructor-led synthesis and discussion | Nature of Science |

## Recommended instructor preparation

Before class, instructors should prepare:

- NeuSpecKit executable or Python environment;
- activation-material table;
- activity measurement dataset;
- reaction cross-section files;
- prior spectrum files, such as 60-group and 113-group spectra;
- worksheet or report prompts;
- a short explanation of underdetermined systems and prior constraints.

## Core teaching questions

The module works best when students are asked to justify their modeling decisions. Suggested discussion questions include:

1. Why can neutron flux not be inferred from a single activation product without assumptions?
2. What does a reaction cross section tell us physically?
3. Why do threshold reactions provide information about higher-energy neutrons?
4. Is a finer energy-group structure always better? Why or why not?
5. What role does the prior spectrum play in an ill-posed inverse problem?
6. When two activation products suggest different spectral corrections, what physical or computational causes might explain the discrepancy?
7. How should scientists communicate results that depend on model assumptions?

## Suggested assessment

For a short implementation, assessment can be based on:

- completed activation-material table;
- cross-section interpretation worksheet;
- generated spectrum-unfolding output;
- comparison of total neutron flux from different group structures;
- short written reflection on prior spectra and model uncertainty.

For a longer course project, students can submit a report comparing neutron spectrum measurement methods, activation-material selection strategies, or applications of neutron activation analysis.

## Notes for manuscript preparation

For journal submission, this repository can be cited as the reproducible teaching-resource companion to an article introducing the module. The paper should focus on the pedagogical value of the activity rather than serving as a complete software manual.

Recommended manuscript emphasis:

- indirect measurement in nuclear physics;
- ill-posed inverse problems as an undergraduate teaching topic;
- the role of prior spectra and physical judgment;
- compact computational laboratory design;
- representative student tasks and outputs.
