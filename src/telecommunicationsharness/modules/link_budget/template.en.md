# Introduction

This document presents the optical power budget of @@LINKS@@ fibre links and the PoE power balance of @@SWITCHES@@ switches.

# Design data

The attenuation of each fibre type comes from @@FIBRES_SOURCE@@, and the minimum launch power and sensitivity of each transceiver from @@TRANSCEIVERS_SOURCE@@. A loss of @@CONNECTOR@@ dB per connector, @@SPLICE@@ dB per splice and a safety margin of @@SAFETY@@ dB are adopted (@@LOSSES_SOURCE@@). The PoE budget and ports of each switch come from @@SWITCHES_SOURCE@@.

# General calculation methodology

The loss of a link, its budget and the margin left are:

$$A = L\,\alpha + n_c\,a_c + n_e\,a_e \qquad B = P_{tx,min} - S_{rx} \qquad M = B - A - M_s$$

Where:

- $L$: length of the link, in km; $\alpha$: attenuation of the fibre, in dB/km.
- $n_c$, $a_c$: number of connectors and loss of each, in dB.
- $n_e$, $a_e$: number of splices and loss of each, in dB.
- $P_{tx,min}$: minimum launch power of the transceiver, in dBm; $S_{rx}$: receiver sensitivity, in dBm.
- $M_s$: safety margin, in dB.

The link meets if $M \geq 0$. Each switch meets if the sum of the power of its devices does not exceed its PoE budget and it has PoE ports for all of them.

# Calculation

@@LINK_TABLE@@

@@POE_TABLE@@

# Results

The tables above show the margin of each link and the reserve of each switch.

# Conclusions

@@OPEN_MATTERS@@

# References

- Optical power balance of a point-to-point link.
- Attenuations, losses, transceivers, switches and device powers declared by the project, with their source.

# Annexes

## Annex A - Input data

The inputs are the fibre types with their attenuation, the transceivers, the losses per connector and splice, the safety margin, the links, the switches with their PoE budget and ports, and the powered devices with their power.
