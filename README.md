# NeuSpecKit
![NeuSpecKit interface](pic/001.png)

**NeuSpecKit** is an inquiry-based Python GUI module for teaching neutron activation, neutron spectrum unfolding, and ill-posed inverse problems in upper-division undergraduate physics or nuclear engineering courses.

The module turns neutron spectrum unfolding into a **Science Holmes** investigation: students infer an invisible neutron spectrum from indirect experimental evidence, activation products, nuclear reaction cross sections, and a physically motivated prior spectrum.

## Educational purpose

NeuSpecKit is designed to help students experience how scientific knowledge is constructed when direct measurement is not possible. Through a guided computational activity, students connect:

- neutron activation and radioactive decay;
- reaction cross-section data from evaluated nuclear databases;
- energy-group discretization;
- underdetermined linear systems;
- prior spectra and model dependence;
- uncertainty, validation, and the Nature of Science.

Rather than presenting spectrum unfolding as a black-box calculation, the teaching module asks students to compare assumptions, evaluate competing models, and justify physically reasonable solutions.

## Target audience

This module is intended for:

- upper-division undergraduate students in physics, nuclear engineering, or related fields;
- students taking modern physics, introductory nuclear physics, advanced laboratory, or computational physics;
- independent learners interested in neutron spectroscopy, activation analysis, and inverse problems.

## Main modules

| Module | Purpose |
|---|---|
| **Neutron Station** | Introduces the experimental scenario and provides activation data, cross-section files, and prior spectra through guided inquiry tasks. |
| **Cross Section Plot** | Visualizes neutron reaction cross sections for reactions such as (n,γ), (n,p), and (n,α). |
| **Data Preparation** | Converts activation-material information, cross-section data, and energy-bin structures into response-matrix parameters. |
| **Spectrum Inversion** | Performs neutron spectrum unfolding using activation-product information and a prior spectrum. |
| **Spectrum Comparison** | Supports comparison of calculated, prior, and reference spectra. |
| **Error Analysis** | Provides advanced analysis of activity uncertainty and error propagation. |

## Suggested teaching flow

A compact teaching implementation can be completed in approximately **3 hours**:

1. Introduce neutron activation, activity, half-life, reaction cross sections, and indirect neutron measurement.
2. Use the Neutron Station to collect experimental information and activity data.
3. Plot and compare reaction cross sections from nuclear data files.
4. Build activation-equation coefficient files using the Data Preparation module.
5. Perform neutron spectrum unfolding using 60-group and 113-group structures.
6. Compare the unfolded spectra and discuss mathematical versus physical interpretations of ill-posed problems.

## Repository contents

Recommended organization:

```text
NeuSpecKit/
├── README.md
├── CITATION.cff
├── LICENSE.md
├── Teaching Guide/
│   ├── [Chinese teaching manual]
│   └── [English teaching manual]
├── source code/
└── pic/
```

## Teaching guide

The instructor-facing teaching manuals are provided in the [`Teaching Guide`](Teaching%20Guide) folder. The folder currently contains the teaching manual PDF, and both Chinese and English versions will be included there in future updates.

## Citation

If you use this module in teaching or research, please cite this repository. A machine-readable citation file is provided in [`CITATION.cff`](CITATION.cff).

## License

Teaching materials and source code are released under the **Creative Commons Attribution-NonCommercial 4.0 International License (CC BY-NC 4.0)** unless otherwise stated. See [`LICENSE.md`](LICENSE.md).

---
## Author & Contact
**Dr. Li-Fang Chen**  
Science Teaching Materials Development  
📧 Email: lifangchen0507@gmail.com  
🔬 ORCID:  [https://orcid.org/0009-0007-0352-735X](https://orcid.org/0009-0007-0352-735X)

**Dr. Yu-Lim Chen**  
Science Education Methodology Research & Gifted Education   
🌐 Website:  https://scholar.lib.ntnu.edu.tw/en/persons/yu-lim-chen-2  
📧 Email:  chendaneyl@ntnu.edu.tw  
🔬 ORCID:  https://orcid.org/0000-0003-3128-8759  

---


## Related work

This teaching module is associated with the broader SpecKit/NeuSpecKit development for neutron spectrum unfolding using activation reactions.
