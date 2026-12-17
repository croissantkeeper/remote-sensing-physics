# Physical Principles of Remote Sensing · 遥感物理笔记

[中文](README.md) | **English**

Study notes on the physical principles of remote sensing, in seven chapters: from electromagnetic waves to sensors, data inversion, and research applications. Each chapter comes with a typeset PDF and its full LaTeX source.

> **Language:** the notes themselves are written in Chinese. Every chapter includes a bilingual (Chinese–English) glossary, and the formulas, figures and sensor names are language-independent.

## Chapters

| Ch. | Topic | Key concepts | PDF |
| --- | --- | --- | --- |
| 1 | Electromagnetic Fields, Waves and Light | Charges and electric fields, magnetic fields, Maxwell's equations, wave propagation, wavelength and frequency, phase, interference, diffraction, polarization, photon energy, SAR phase | [Chapter 1](chapter-01/Chapter01_Electromagnetic_Fields_Waves_and_Light.pdf) |
| 2 | Interaction of Electromagnetic Radiation with Matter | Refractive index, Snell's law, Fresnel reflection, Beer–Lambert law, Rayleigh and Mie scattering, spectra of vegetation / soil / water / snow / minerals, NDVI, NDWI | [Chapter 2](chapter-02/Chapter02_Interaction_of_Electromagnetic_Radiation_with_Matter.pdf) |
| 3 | Thermal Radiation and Spectroscopy | Blackbody radiation, Planck's law, Wien's displacement law, Stefan–Boltzmann law, emissivity, Kirchhoff's law, energy-level transitions, molecular spectra, brightness temperature and land surface temperature | [Chapter 3](chapter-03/Chapter03_Thermal_Radiation_and_Spectroscopy.pdf) |
| 4 | Radiometry, Atmospheric Effects and Radiative Transfer | Radiant flux, irradiance, radiance, solid angle, atmospheric absorption and scattering, optical depth, the radiative transfer equation, BRDF, TOA reflectance, atmospheric correction, the thermal-infrared observation equation | [Chapter 4](chapter-04/Chapter04_Radiometry_Atmospheric_Effects_and_Radiative_Transfer.pdf) |
| 5 | Sensor Physics and Imaging Systems | Detectors and noise, SNR, quantization, PSF and GSD, multispectral and hyperspectral imaging, thermal-infrared instruments, SAR, InSAR, LiDAR, orbits and the four resolutions | [Chapter 5](chapter-05/Chapter05_Sensor_Physics_and_Imaging_Systems.pdf) |
| 6 | Remote Sensing Data, Calibration and Inversion | DN and radiometric calibration, product levels, geometric and atmospheric correction, mixed pixels, forward models and inversion, Jacobians, regularization, machine learning, validation, spatial leakage, error propagation | [Chapter 6](chapter-06/Chapter06_Remote_Sensing_Data_Calibration_and_Inversion.pdf) |
| 7 | Remote Sensing in Scientific Research | Observables and proxy variables, a sensor-selection workflow, optical / thermal / SAR / LiDAR applications, time series and change detection, a sensor quick reference (Landsat, Sentinel-1/2, MODIS, VIIRS, AVIRIS, EMIT, EnMAP, ECOSTRESS, GEDI, ICESat-2), a framework for reading papers | [Chapter 7](chapter-07/Chapter07_Remote_Sensing_in_Scientific_Research.pdf) |

## What each chapter contains

- Key points and background
- Core principles: phenomena, mechanisms, equations, and when they apply
- Worked examples and derivations
- Links to remote sensing observations, with case studies based on real sensors and products
- Common misconceptions, a bilingual glossary, and a formula sheet
- Review questions with solutions
- Further reading

Chapter 7 ends with a concept map of all seven chapters, a combined formula sheet, and a Chinese–English term index, which together work as a quick reference for the whole set.

## How to use

- **Read it through:** go from Chapter 1 to Chapter 7. Each chapter opens with a short recap of what it builds on.
- **Look up a concept or equation:** open the chapter PDF; the table of contents, sections, and equation references are all clickable. The term index and formula sheet at the end of Chapter 7 are another good entry point.
- **For a project or a paper:** start from the sensor-selection workflow and the paper-reading framework in Chapter 7, and go back to earlier chapters when you need the physics.
- **Edit the content:** `main.tex` in each chapter folder is the complete source; the other `.tex` fragments and scripts are for maintenance.

Sensor status and parameters were checked as of December 2026; for actual data use, refer to the latest official documentation. Issues and pull requests are welcome.

## License

The notes in this repository are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt them for any purpose, including commercially, as long as you give appropriate credit (the author and a link to this repository) and indicate if changes were made.
