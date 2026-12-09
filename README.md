# NeuSpecKit

<p align="center">
  <img src="pic/001.png" alt="NeuSpecKit logo" width="420">
</p>

**NeuSpecKit** is an inquiry-based Python GUI module for teaching neutron activation, neutron spectrum unfolding, and ill-posed inverse problems in upper-division undergraduate physics or nuclear engineering courses.

The repository provides the NeuSpecKit software, source code, citation metadata, and complete teaching manuals for classroom implementation. The module turns neutron spectrum unfolding into a **Science Holmes** investigation: students infer an invisible neutron spectrum from indirect experimental evidence, activation products, nuclear reaction cross sections, and a physically motivated prior spectrum.

## Download

The recommended way to use NeuSpecKit is to download the latest Windows executable from the GitHub [**Releases** page](https://github.com/lifangchen2021/NeuSpecKit/releases/latest).

- **For instructors and students:** download `NeuSpecKit.v1.0.0.exe` (English interface). No Python installation is required.
- **For developers:** see the `source code` folder.
- **For teaching materials:** see the `Teaching Guide` folder.

The Windows executable is distributed through GitHub **Releases** rather than stored directly in this repository.

## Quick start

For most instructors and students, no Python installation is required.

1. Download `NeuSpecKit.v1.0.0.exe` from the **Releases** page.
2. Run the downloaded executable directly; no extraction is required.
3. Open the teaching manual in the `Teaching Guide` folder.
4. Follow the activity sequence in the teaching manual and use the included example data files.

The source code is provided separately for transparency, reproducibility, and further development.

## Running from source

The executable release is recommended for classroom users. Running from source is intended for developers, reviewers, or users who want to inspect or modify the Python code.

```bash
pip install -r requirements.txt
python "source code/NeuSpecKit_Chinese.py"
```

The command above launches the Chinese-interface version from source. The English-interface source entry point is `source code/NeuSpecKit.py`. The current Release provides the English Windows executable; teaching manuals are available in both English and Traditional Chinese.

## Teaching guide

All instructor-facing teaching materials are provided in the [`Teaching Guide`](Teaching%20Guide) folder.

The teaching manual includes the theoretical background, activity design, guided questions, formulas, worksheets, software workflow, example outputs, and verification notes required to implement the module in class.

Chinese and English versions of the teaching manual are provided in this folder.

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

A compact teaching implementation can be completed in approximately **3 hours**. The complete lesson sequence, classroom activities, guiding questions, theoretical formulas, assignments, and example outputs are provided in the teaching manual.

## Repository contents

```text
NeuSpecKit/
├── README.md
├── CITATION.cff
├── LICENSE.md
├── requirements.txt
├── Teaching Guide/
│   ├── [Chinese teaching manual]
│   └── [English teaching manual]
├── source code/
└── pic/
```

Executable packages are distributed through the GitHub **Releases** page and are not stored directly in the repository.

## Citation

If you use this module in teaching or research, please cite this repository. A machine-readable citation file is provided in [`CITATION.cff`](CITATION.cff).

## License

Teaching materials and source code are released under the **Creative Commons Attribution-NonCommercial 4.0 International License (CC BY-NC 4.0)** unless otherwise stated. See [`LICENSE.md`](LICENSE.md).

---

## Author & Contact

**Dr. Li-Fang Chen**  
Science Teaching Materials Development, Nuclear Engineering, Radiation Safety & Software Development  
📧 Email: lifangchen0507@gmail.com  
🔬 ORCID: [https://orcid.org/0009-0007-0352-735X](https://orcid.org/0009-0007-0352-735X)

**Dr. Tai-Hung Wu**  
Theoretical Physics, Nuclear Engineering & Risk Assessment  
📧 Email: thwu@nari.org.tw  
🔬 ORCID: [https://orcid.org/0000-0002-9150-5850](https://orcid.org/0000-0002-9150-5850)

---

## Related Work

NeuSpecKit bridges research-oriented neutron spectrum unfolding and inquiry-based physics education. It builds upon previous research and educational developments.

### Research Foundations

- **SpecKit (SoftwareX):** Chen, L.-F. (2025). [SpecKit: an integrated toolkit for neutron spectrum unfolding using activation reactions](https://doi.org/10.1016/j.softx.2025.102456). *SoftwareX*, 32, 102456. Provides the computational foundation for NeuSpecKit.
- **Energy-group resolution (Kerntechnik):** Chen, L.-F. and Chen, Y.-L. (2026). [Effects of energy-group resolution on SpecKit-based neutron spectrum unfolding](https://doi.org/10.1515/kern-2026-0026). *Kerntechnik*. Provides the scientific background for the comparative energy-group learning activities in NeuSpecKit.

### Companion Educational Module

- **DiffraLab (European Journal of Physics):** Chen, L.-F. and Chen, Y.-L. (2026). [DiffraLab: an interactive dual-modeling platform for exploring neutron and X-ray diffraction principles in undergraduate education](https://doi.org/10.1088/1361-6404/ae3e2e). *European Journal of Physics*, 47, 025501. DiffraLab and NeuSpecKit are complementary educational modules developed within the same neutron science station framework, addressing diffraction physics and neutron spectrum unfolding, respectively.
