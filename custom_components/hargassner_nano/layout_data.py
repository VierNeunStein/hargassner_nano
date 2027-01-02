"""Built-in channel layouts.

A Hargassner boiler sends one line per second: "pm" followed by all analog values and
then the digital status words. Which value means what depends on the firmware. The
boiler describes its own layout in the <DAQPRJ> header of the log files it writes to
the SD card; the definitions below use exactly that format, so a new layout can be
added by pasting the <DAQPRJ>...</DAQPRJ> block of a DAQ file as a new entry.

The lists were compiled from the DAQPRJ definitions collected by the projects
nano_pk (https://github.com/TheRealKillaruna/nano_pk) and IP-HargassnerIntegration
(https://github.com/bauer-group/IP-HargassnerIntegration). Thank you!

Keys are stored in config entries. Never rename a key or reorder the channels of an
existing entry; add a new entry instead.
"""

from __future__ import annotations

from typing import Final

# key -> (title, DAQPRJ definition)
BUILTIN_LAYOUTS: Final[dict[str, tuple[str, str]]] = {
    # Verified against the display of a Nano.2 (2026-11). Factory channel list of the Nano.2 plus 'Programm HKM1'
# and three integer channels after TBs_1; ids 94 and 95 are not identified, id 93 is assumed.
    "nano2_124": (
        "Nano.2 (124 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK" dop="0"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRL" unit="°C"/>
<CHANNEL id="6" name="TRLsoll" unit="°C" dop="0"/>
<CHANNEL id="7" name="Spreizung" unit="°C"/>
<CHANNEL id="8" name="TRG" unit="°C"/>
<CHANNEL id="9" name="SZist" unit="%" dop="0"/>
<CHANNEL id="10" name="SZsoll" unit="%"/>
<CHANNEL id="11" name="TPo" unit="°C"/>
<CHANNEL id="12" name="TPm" unit="°C"/>
<CHANNEL id="13" name="TPu" unit="°C"/>
<CHANNEL id="14" name="Puff Füllgrad" unit="%" dop="0"/>
<CHANNEL id="15" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="16" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="17" name="PuffZustand" dop="0"/>
<CHANNEL id="18" name="Max Anf Kessel" dop="0"/>
<CHANNEL id="19" name="TFW" unit="°C" dop="0"/>
<CHANNEL id="20" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="21" name="ESsoll" unit="%"/>
<CHANNEL id="22" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="23" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="24" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="25" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="26" name="ESRegler" unit="%" dop="0"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%" dop="0"/>
<CHANNEL id="29" name="Programm" dop="0"/>
<CHANNEL id="30" name="Störungs Nr" dop="0"/>
<CHANNEL id="31" name="Max Anf ZenPuf" unit="°C" dop="0"/>
<CHANNEL id="32" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="33" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="34" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="35" name="I Sr" unit="mA" dop="0"/>
<CHANNEL id="36" name="I Rein" unit="mA" dop="0"/>
<CHANNEL id="37" name="BLDC_ES ist" unit="rpm" dop="0"/>
<CHANNEL id="38" name="BLDC_ES soll" unit="rpm" dop="0"/>
<CHANNEL id="39" name="LZ ES seit Füll." unit="Min" dop="0"/>
<CHANNEL id="40" name="LZ ES seit Ent." unit="Min" dop="0"/>
<CHANNEL id="41" name="Anzahl Entasch." dop="0"/>
<CHANNEL id="42" name="Anzahl SR Beweg." dop="0"/>
<CHANNEL id="43" name="Lagerstand" unit="kg" dop="0"/>
<CHANNEL id="44" name="Verbrauchszähler" unit="kg" dop="0"/>
<CHANNEL id="45" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="46" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="47" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="48" name="U_Lambda" unit="mV"/>
<CHANNEL id="49" name="U Netzteil" unit="mV" dop="0"/>
<CHANNEL id="50" name="T Spülung" unit="°C"/>
<CHANNEL id="51" name="BRT" unit="°C"/>
<CHANNEL id="52" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="53" name="TVG" unit="°C"/>
<CHANNEL id="54" name="TVG2" unit="°C"/>
<CHANNEL id="55" name="AIN17" unit="V"/>
<CHANNEL id="56" name="Taus" unit="°C"/>
<CHANNEL id="57" name="TA Gem." unit="°C"/>
<CHANNEL id="58" name="Effizienz" unit="%"/>
<CHANNEL id="59" name="Programm HKM1" dop="0"/>
<CHANNEL id="60" name="ExtHK Solltmp." unit="°C" dop="0"/>
<CHANNEL id="61" name="TVL_A" unit="°C"/>
<CHANNEL id="62" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="63" name="TRA_A" unit="°C"/>
<CHANNEL id="64" name="TRs_A" unit="°C"/>
<CHANNEL id="65" name="HKZustand_A" dop="0"/>
<CHANNEL id="66" name="FRA Zustand" dop="0"/>
<CHANNEL id="67" name="HKPA Status" dop="0"/>
<CHANNEL id="68" name="TVL_1" unit="°C"/>
<CHANNEL id="69" name="TVLs_1" unit="°C" dop="0"/>
<CHANNEL id="70" name="TRA_1" unit="°C"/>
<CHANNEL id="71" name="TRs_1" unit="°C"/>
<CHANNEL id="72" name="HKZustand_1" dop="0"/>
<CHANNEL id="73" name="FR1 Zustand" dop="0"/>
<CHANNEL id="74" name="HKP1 Status" dop="0"/>
<CHANNEL id="75" name="TVL_2" unit="°C"/>
<CHANNEL id="76" name="TVLs_2" unit="°C" dop="0"/>
<CHANNEL id="77" name="TRA_2" unit="°C"/>
<CHANNEL id="78" name="TRs_2" unit="°C"/>
<CHANNEL id="79" name="HKZustand_2" dop="0"/>
<CHANNEL id="80" name="FR2 Zustand" dop="0"/>
<CHANNEL id="81" name="HKP2 Status" dop="0"/>
<CHANNEL id="82" name="TVL_B" unit="°C"/>
<CHANNEL id="83" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="84" name="TRA_B" unit="°C"/>
<CHANNEL id="85" name="TRs_B" unit="°C"/>
<CHANNEL id="86" name="HKZustand_B" dop="0"/>
<CHANNEL id="87" name="FRB Zustand" dop="0"/>
<CHANNEL id="88" name="HKPB Status" dop="0"/>
<CHANNEL id="89" name="TBA" unit="°C"/>
<CHANNEL id="90" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="91" name="TB1" unit="°C"/>
<CHANNEL id="92" name="TBs_1" unit="°C" dop="0"/>
<CHANNEL id="93" name="BoiZustand_1" dop="0"/>
<CHANNEL id="94" name="dummy1" dop="0"/>
<CHANNEL id="95" name="dummy2" dop="0"/>
<CHANNEL id="96" name="TBB" unit="°C"/>
<CHANNEL id="97" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="98" name="HKR Anf" unit="°C"/>
<CHANNEL id="99" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="100" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="101" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="102" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="103" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="104" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="105" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="106" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="107" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="108" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="109" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="110" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="111" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="112" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="113" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="114" name="Anf. HKR15" unit="°C" dop="0"/>
<CHANNEL id="115" name="Wasserdruck" unit="bar" dop="2"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Störung"/>
<CHANNEL id="0" bit="1" name="Stb"/>
<CHANNEL id="0" bit="2" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="RLP/PuffP"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="Es Rein Endl"/>
<CHANNEL id="1" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="2" bit="24" name="HK-P Poolp"/>
<CHANNEL id="2" bit="25" name="HK-P Primp"/>
<CHANNEL id="2" bit="26" name="HK-P MA"/>
<CHANNEL id="2" bit="27" name="HK-P MZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="Aschebox"/>
<CHANNEL id="4" bit="1" name="Netztrafo"/>
<CHANNEL id="4" bit="2" name="Netzrelais"/>
<CHANNEL id="4" bit="4" name="Lagerraum"/>
<CHANNEL id="4" bit="6" name="FLP"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="Spülung Aktiv"/>
<CHANNEL id="4" bit="15" name="ExtHK vorh"/>
<CHANNEL id="4" bit="16" name="ExtHK_2 vorh"/>
<CHANNEL id="4" bit="17" name="ExtHK_3 vorh"/>
<CHANNEL id="6" bit="0" name="ExtHK Anf"/>
<CHANNEL id="6" bit="2" name="ExtHK_2 Anf"/>
<CHANNEL id="6" bit="3" name="ExtHK_3 Anf"/>
<CHANNEL id="6" bit="4" name="ExtHK Pumpe"/>
<CHANNEL id="6" bit="6" name="ExtHK_2 Pumpe"/>
<CHANNEL id="6" bit="7" name="ExtHK_3 Pumpe"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="13" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="14" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK1 Run"/>
<CHANNEL id="6" bit="17" name="KASK2 Run"/>
<CHANNEL id="6" bit="18" name="KASK3 Run"/>
<CHANNEL id="6" bit="19" name="KASK4 Run"/>
<CHANNEL id="6" bit="20" name="KASK1 OK"/>
<CHANNEL id="6" bit="21" name="KASK2 OK"/>
<CHANNEL id="6" bit="22" name="KASK3 OK"/>
<CHANNEL id="6" bit="23" name="KASK4 OK"/>
<CHANNEL id="6" bit="24" name="Kask KWK Out"/>
<CHANNEL id="6" bit="25" name="Kask FW Out"/>
<CHANNEL id="6" bit="26" name="KASK KWK OK"/>
<CHANNEL id="6" bit="27" name="KASK FW OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # DAQPRJ block and line of a Nano.4 25, contributed by Lackii (issue #4). The block of the boiler describes
    # 174 values, but it sends 177. The three others were added as dummy1 to dummy3. The number formats prove
    # where they are up to a few whole numbers: ids 59 to 64, 126 to 128 and 130 to 132 may be swapped among
    # each other. No entity except the optional ones for all other channels uses them.
    "nano4_v14_1_q": (
        "Nano.4, V14.1HAR.q (177 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK" dop="0"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRL" unit="°C"/>
<CHANNEL id="6" name="TRLsoll" unit="°C" dop="0"/>
<CHANNEL id="7" name="Spreizung" unit="°C"/>
<CHANNEL id="8" name="TRG" unit="°C"/>
<CHANNEL id="9" name="SZist" unit="%" dop="0"/>
<CHANNEL id="10" name="SZsoll" unit="%"/>
<CHANNEL id="11" name="TPo" unit="°C"/>
<CHANNEL id="12" name="TPm" unit="°C"/>
<CHANNEL id="13" name="TPu" unit="°C"/>
<CHANNEL id="14" name="Puff Füllgrad" unit="%" dop="0"/>
<CHANNEL id="15" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="16" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="17" name="PuffZustand" dop="0"/>
<CHANNEL id="18" name="Max Anf Kessel" dop="0"/>
<CHANNEL id="19" name="TFW" unit="°C" dop="0"/>
<CHANNEL id="20" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="21" name="ESsoll" unit="%"/>
<CHANNEL id="22" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="23" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="24" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="25" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="26" name="ESRegler" unit="%" dop="0"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%" dop="0"/>
<CHANNEL id="29" name="Programm" dop="0"/>
<CHANNEL id="30" name="Störungs Nr" dop="0"/>
<CHANNEL id="31" name="Max Anf ZenPuf" unit="°C" dop="0"/>
<CHANNEL id="32" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="33" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="34" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="35" name="I Sr" unit="mA" dop="0"/>
<CHANNEL id="36" name="I Rein" unit="mA" dop="0"/>
<CHANNEL id="37" name="BLDC_ES ist" unit="rpm" dop="0"/>
<CHANNEL id="38" name="BLDC_ES soll" unit="rpm" dop="0"/>
<CHANNEL id="39" name="LZ ES seit Füll." unit="Min" dop="0"/>
<CHANNEL id="40" name="LZ ES seit Ent." unit="Min" dop="0"/>
<CHANNEL id="41" name="Anzahl Entasch." dop="0"/>
<CHANNEL id="42" name="Anzahl SR Beweg." dop="0"/>
<CHANNEL id="43" name="Lagerstand" unit="kg" dop="0"/>
<CHANNEL id="44" name="Verbrauchszähler" unit="kg" dop="0"/>
<CHANNEL id="45" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="46" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="47" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="48" name="U_Lambda" unit="mV"/>
<CHANNEL id="49" name="U Netzteil" unit="mV" dop="0"/>
<CHANNEL id="50" name="T Spülung" unit="°C"/>
<CHANNEL id="51" name="BRT" unit="°C"/>
<CHANNEL id="52" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="53" name="TVG" unit="°C"/>
<CHANNEL id="54" name="TVG2" unit="°C"/>
<CHANNEL id="55" name="AIN17" unit="V"/>
<CHANNEL id="56" name="Taus" unit="°C"/>
<CHANNEL id="57" name="TA Gem." unit="°C"/>
<CHANNEL id="58" name="Effizienz" unit="%"/>
<CHANNEL id="59" name="Programm HKM1" dop="0"/>
<CHANNEL id="60" name="Programm HKM2" dop="0"/>
<CHANNEL id="61" name="dummy1" dop="0"/>
<CHANNEL id="62" name="ExtHK Solltmp." unit="°C" dop="0"/>
<CHANNEL id="63" name="ExtHK_2 Solltmp." unit="°C" dop="0"/>
<CHANNEL id="64" name="ExtHK_3 Solltmp." unit="°C" dop="0"/>
<CHANNEL id="65" name="TVL_A" unit="°C"/>
<CHANNEL id="66" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="67" name="TRA_A" unit="°C"/>
<CHANNEL id="68" name="TRs_A" unit="°C"/>
<CHANNEL id="69" name="HKZustand_A" dop="0"/>
<CHANNEL id="70" name="FRA Zustand" dop="0"/>
<CHANNEL id="71" name="HKPA Status" dop="0"/>
<CHANNEL id="72" name="TVL_1" unit="°C"/>
<CHANNEL id="73" name="TVLs_1" unit="°C" dop="0"/>
<CHANNEL id="74" name="TRA_1" unit="°C"/>
<CHANNEL id="75" name="TRs_1" unit="°C"/>
<CHANNEL id="76" name="HKZustand_1" dop="0"/>
<CHANNEL id="77" name="FR1 Zustand" dop="0"/>
<CHANNEL id="78" name="HKP1 Status" dop="0"/>
<CHANNEL id="79" name="TVL_2" unit="°C"/>
<CHANNEL id="80" name="TVLs_2" unit="°C" dop="0"/>
<CHANNEL id="81" name="TRA_2" unit="°C"/>
<CHANNEL id="82" name="TRs_2" unit="°C"/>
<CHANNEL id="83" name="HKZustand_2" dop="0"/>
<CHANNEL id="84" name="FR2 Zustand" dop="0"/>
<CHANNEL id="85" name="HKP2 Status" dop="0"/>
<CHANNEL id="86" name="TVL_3" unit="°C"/>
<CHANNEL id="87" name="TVLs_3" unit="°C" dop="0"/>
<CHANNEL id="88" name="TRA_3" unit="°C"/>
<CHANNEL id="89" name="TRs_3" unit="°C"/>
<CHANNEL id="90" name="HKZustand_3" dop="0"/>
<CHANNEL id="91" name="FR3 Zustand" dop="0"/>
<CHANNEL id="92" name="HKP3 Status" dop="0"/>
<CHANNEL id="93" name="TVL_4" unit="°C"/>
<CHANNEL id="94" name="TVLs_4" unit="°C" dop="0"/>
<CHANNEL id="95" name="TRA_4" unit="°C"/>
<CHANNEL id="96" name="TRs_4" unit="°C"/>
<CHANNEL id="97" name="HKZustand_4" dop="0"/>
<CHANNEL id="98" name="FR4 Zustand" dop="0"/>
<CHANNEL id="99" name="HKP4 Status" dop="0"/>
<CHANNEL id="100" name="TVL_5" unit="°C"/>
<CHANNEL id="101" name="TVLs_5" unit="°C" dop="0"/>
<CHANNEL id="102" name="TRA_5" unit="°C"/>
<CHANNEL id="103" name="TRs_5" unit="°C"/>
<CHANNEL id="104" name="HKZustand_5" dop="0"/>
<CHANNEL id="105" name="FR5 Zustand" dop="0"/>
<CHANNEL id="106" name="HKP5 Status" dop="0"/>
<CHANNEL id="107" name="TVL_6" unit="°C"/>
<CHANNEL id="108" name="TVLs_6" unit="°C" dop="0"/>
<CHANNEL id="109" name="TRA_6" unit="°C"/>
<CHANNEL id="110" name="TRs_6" unit="°C"/>
<CHANNEL id="111" name="HKZustand_6" dop="0"/>
<CHANNEL id="112" name="FR6 Zustand" dop="0"/>
<CHANNEL id="113" name="HKP6 Status" dop="0"/>
<CHANNEL id="114" name="TVL_B" unit="°C"/>
<CHANNEL id="115" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="116" name="TRA_B" unit="°C"/>
<CHANNEL id="117" name="TRs_B" unit="°C"/>
<CHANNEL id="118" name="HKZustand_B" dop="0"/>
<CHANNEL id="119" name="FRB Zustand" dop="0"/>
<CHANNEL id="120" name="HKPB Status" dop="0"/>
<CHANNEL id="121" name="TBA" unit="°C"/>
<CHANNEL id="122" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="123" name="TB1" unit="°C"/>
<CHANNEL id="124" name="TBs_1" unit="°C" dop="0"/>
<CHANNEL id="125" name="TB2" unit="°C"/>
<CHANNEL id="126" name="TBs_2" unit="°C" dop="0"/>
<CHANNEL id="127" name="BoiZustand_2" dop="0"/>
<CHANNEL id="128" name="dummy2" dop="0"/>
<CHANNEL id="129" name="TB3" unit="°C"/>
<CHANNEL id="130" name="TBs_3" unit="°C" dop="0"/>
<CHANNEL id="131" name="BoiZustand_3" dop="0"/>
<CHANNEL id="132" name="dummy3" dop="0"/>
<CHANNEL id="133" name="TBB" unit="°C"/>
<CHANNEL id="134" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="135" name="HKR Anf" unit="°C"/>
<CHANNEL id="136" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="137" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="138" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="139" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="140" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="141" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="142" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="143" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="144" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="145" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="146" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="147" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="148" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="149" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="150" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="151" name="Anf. HKR15" unit="°C" dop="0"/>
<CHANNEL id="152" name="TPO_ZusPuf1" unit="°C"/>
<CHANNEL id="153" name="TPM_ZusPuf1" unit="°C"/>
<CHANNEL id="154" name="TPU_ZusPuf1" unit="°C"/>
<CHANNEL id="155" name="TPO_ZusPuf2" unit="°C"/>
<CHANNEL id="156" name="TPM_ZusPuf2" unit="°C"/>
<CHANNEL id="157" name="TPU_ZusPuf2" unit="°C"/>
<CHANNEL id="158" name="eCleaner U-HV" unit="kV"/>
<CHANNEL id="159" name="eCleaner U-HVs" unit="kV"/>
<CHANNEL id="160" name="eCleaner I-Elek" unit="µA"/>
<CHANNEL id="161" name="eCleaner U-ZK" unit="V"/>
<CHANNEL id="162" name="eCleaner U-NT" unit="V"/>
<CHANNEL id="163" name="eCleaner I-NT" unit="mA"/>
<CHANNEL id="164" name="eCleaner Max_U-HV" unit="kV"/>
<CHANNEL id="165" name="eCleaner Temp" unit="°C"/>
<CHANNEL id="166" name="eCleaner Ueberschlag" dop="0"/>
<CHANNEL id="167" name="eCleaner Leistung" unit="%" dop="0"/>
<CHANNEL id="168" name="Wasserdruck" unit="bar" dop="2"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Störung"/>
<CHANNEL id="0" bit="1" name="Stb"/>
<CHANNEL id="0" bit="2" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="RLP/PuffP"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="Es Rein Endl"/>
<CHANNEL id="1" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="2" bit="24" name="HK-P Poolp"/>
<CHANNEL id="2" bit="25" name="HK-P Primp"/>
<CHANNEL id="2" bit="26" name="HK-P MA"/>
<CHANNEL id="2" bit="27" name="HK-P MZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="Aschebox"/>
<CHANNEL id="4" bit="1" name="Netztrafo"/>
<CHANNEL id="4" bit="2" name="Netzrelais"/>
<CHANNEL id="4" bit="4" name="Lagerraum"/>
<CHANNEL id="4" bit="6" name="FLP"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="Spülung Aktiv"/>
<CHANNEL id="4" bit="15" name="ExtHK vorh"/>
<CHANNEL id="4" bit="16" name="ExtHK_2 vorh"/>
<CHANNEL id="4" bit="17" name="ExtHK_3 vorh"/>
<CHANNEL id="6" bit="0" name="ExtHK Anf"/>
<CHANNEL id="6" bit="2" name="ExtHK_2 Anf"/>
<CHANNEL id="6" bit="3" name="ExtHK_3 Anf"/>
<CHANNEL id="6" bit="4" name="ExtHK Pumpe"/>
<CHANNEL id="6" bit="6" name="ExtHK_2 Pumpe"/>
<CHANNEL id="6" bit="7" name="ExtHK_3 Pumpe"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="13" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="14" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK1 Run"/>
<CHANNEL id="6" bit="17" name="KASK2 Run"/>
<CHANNEL id="6" bit="18" name="KASK3 Run"/>
<CHANNEL id="6" bit="19" name="KASK4 Run"/>
<CHANNEL id="6" bit="20" name="KASK1 OK"/>
<CHANNEL id="6" bit="21" name="KASK2 OK"/>
<CHANNEL id="6" bit="22" name="KASK3 OK"/>
<CHANNEL id="6" bit="23" name="KASK4 OK"/>
<CHANNEL id="6" bit="24" name="Kask KWK Out"/>
<CHANNEL id="6" bit="25" name="Kask FW Out"/>
<CHANNEL id="6" bit="26" name="KASK KWK OK"/>
<CHANNEL id="6" bit="27" name="KASK FW OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # DAQPRJ block and lines of an Eco-HK 50.4, contributed by Mickl312 (issue #7). The block of the boiler
    # describes 143 values, but it sends 144. The other one was added as dummy1. The number formats prove that it
    # is directly before or directly behind 'ExtHK Solltmp.'; no entity except an optional one uses that channel.
    # dop="2" of 'ATÜ' was removed: the boiler sends -20 without decimals if that probe is not installed.
    "eco_hk_v30_0_e1": (
        "Eco-HK, V30.0HAR.e1 (144 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK" dop="0"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRL" unit="°C"/>
<CHANNEL id="6" name="TRLsoll" unit="°C"/>
<CHANNEL id="7" name="GBF" unit="°" dop="0"/>
<CHANNEL id="8" name="GBF soll" unit="°" dop="0"/>
<CHANNEL id="9" name="Förder" unit="%" dop="0"/>
<CHANNEL id="10" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="11" name="SZ" unit="%" dop="0"/>
<CHANNEL id="12" name="SZsoll" unit="%" dop="0"/>
<CHANNEL id="13" name="UD" unit="Pa" dop="0"/>
<CHANNEL id="14" name="UD rel" unit="%" dop="0"/>
<CHANNEL id="15" name="UD_NO_FILT" unit="Pa" dop="0"/>
<CHANNEL id="16" name="PLK" unit="%" dop="0"/>
<CHANNEL id="17" name="PLKsoll" unit="%" dop="0"/>
<CHANNEL id="18" name="TLK" unit="%" dop="0"/>
<CHANNEL id="19" name="TLKsoll" unit="%" dop="0"/>
<CHANNEL id="20" name="TPo" unit="°C"/>
<CHANNEL id="21" name="TPm" unit="°C"/>
<CHANNEL id="22" name="TPu" unit="°C"/>
<CHANNEL id="23" name="Pufferfüllgrad" unit="%" dop="0"/>
<CHANNEL id="24" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="25" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="26" name="PuffZustand" dop="0"/>
<CHANNEL id="27" name="Max Anf Kessel" unit="°C" dop="0"/>
<CHANNEL id="28" name="TRG" unit="°C"/>
<CHANNEL id="29" name="BRT" unit="°C"/>
<CHANNEL id="30" name="ATÜ" unit="°C"/>
<CHANNEL id="31" name="ETÜ" unit="°C" dop="0"/>
<CHANNEL id="32" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="33" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="34" name="max.Leist.BRT" unit="%"/>
<CHANNEL id="35" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="36" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="37" name="max.Leist.ExtHK" unit="%"/>
<CHANNEL id="38" name="TVG" unit="°C"/>
<CHANNEL id="39" name="TVG2" unit="°C"/>
<CHANNEL id="40" name="Programm" dop="0"/>
<CHANNEL id="41" name="Störungs Nr" dop="0"/>
<CHANNEL id="42" name="Max Anf ZenPuf" unit="°C" dop="0"/>
<CHANNEL id="43" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="44" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="45" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="46" name="I Ahf" unit="mA" dop="0"/>
<CHANNEL id="47" name="I OP1" unit="mA" dop="0"/>
<CHANNEL id="48" name="I OPT2" unit="mA" dop="0"/>
<CHANNEL id="49" name="I RW" unit="mA" dop="0"/>
<CHANNEL id="50" name="I Vert" unit="mA" dop="0"/>
<CHANNEL id="51" name="Fördermenge Ist" unit="%"/>
<CHANNEL id="52" name="Fördermenge Takt" unit="s"/>
<CHANNEL id="53" name="BSZ_LB_ENT" unit="min"/>
<CHANNEL id="54" name="BSZ_ENT_KLEIN" dop="0"/>
<CHANNEL id="55" name="BSZ_ES_PEL" unit="min"/>
<CHANNEL id="56" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="57" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="58" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="59" name="U_Lambda" unit="mV"/>
<CHANNEL id="60" name="Es2RostPos" unit="°" dop="0"/>
<CHANNEL id="61" name="AschRostPos" unit="°" dop="0"/>
<CHANNEL id="62" name="Er2Rost Torque" unit="Nm" dop="0"/>
<CHANNEL id="63" name="ArRost Torque" unit="Nm" dop="0"/>
<CHANNEL id="64" name="Er2Rost NmSoll" unit="Nm" dop="0"/>
<CHANNEL id="65" name="ArRost NmSoll" unit="Nm" dop="0"/>
<CHANNEL id="66" name="Mode Fw" dop="0"/>
<CHANNEL id="67" name="TFW" unit="°C"/>
<CHANNEL id="68" name="ExtHK Spg" unit="V" dop="2"/>
<CHANNEL id="69" name="Wasserdruck" unit="bar" dop="2"/>
<CHANNEL id="70" name="Spreizung" unit="°C"/>
<CHANNEL id="71" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="72" name="TÜB" unit="°C" dop="0"/>
<CHANNEL id="73" name="TÜB2" unit="°C" dop="0"/>
<CHANNEL id="74" name="Taus" unit="°C"/>
<CHANNEL id="75" name="TA Gem." unit="°C"/>
<CHANNEL id="76" name="Effizienz" unit="%"/>
<CHANNEL id="77" name="dummy1" dop="0"/>
<CHANNEL id="78" name="ExtHK Solltmp." unit="°C" dop="0"/>
<CHANNEL id="79" name="TVL_A" unit="°C"/>
<CHANNEL id="80" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="81" name="TRA_A" unit="°C"/>
<CHANNEL id="82" name="TRs_A" unit="°C"/>
<CHANNEL id="83" name="HKZustand_A" dop="0"/>
<CHANNEL id="84" name="FRA Zustand" dop="0"/>
<CHANNEL id="85" name="HKPA Status" dop="0"/>
<CHANNEL id="86" name="TVL_B" unit="°C"/>
<CHANNEL id="87" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="88" name="TRA_B" unit="°C"/>
<CHANNEL id="89" name="TRs_B" unit="°C"/>
<CHANNEL id="90" name="HKZustand_B" dop="0"/>
<CHANNEL id="91" name="FRB Zustand" dop="0"/>
<CHANNEL id="92" name="HKPB Status" dop="0"/>
<CHANNEL id="93" name="TBA" unit="°C"/>
<CHANNEL id="94" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="95" name="TBB" unit="°C"/>
<CHANNEL id="96" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="97" name="HKR Anf" unit="°C"/>
<CHANNEL id="98" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="99" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="100" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="101" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="102" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="103" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="104" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="105" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="106" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="107" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="108" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="109" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="110" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="111" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="112" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="113" name="Anf. HKR15" unit="°C" dop="0"/>
<CHANNEL id="114" name="eCleaner 1 U-HV" unit="kV"/>
<CHANNEL id="115" name="eCleaner 1 I-Elek" unit="µA"/>
<CHANNEL id="116" name="eCleaner 1 U-ZK" unit="V"/>
<CHANNEL id="117" name="eCleaner 1 U-NT" unit="V"/>
<CHANNEL id="118" name="eCleaner 1 I-NT" unit="mA"/>
<CHANNEL id="119" name="eCleaner 1 Max_U-HV" unit="kV"/>
<CHANNEL id="120" name="eCleaner 1 Temp" unit="°C"/>
<CHANNEL id="121" name="eCleaner 1 Ueberschlag" dop="0"/>
<CHANNEL id="122" name="eCleaner 1 Leistung" unit="%" dop="0"/>
<CHANNEL id="123" name="eCleaner INI" dop="0"/>
<CHANNEL id="124" name="FWS1 Wq" unit="°C"/>
<CHANNEL id="125" name="FWS1 Auslaufsoll" unit="°C" dop="0"/>
<CHANNEL id="126" name="FWS1 Auslaufist" unit="°C"/>
<CHANNEL id="127" name="FWS1 Durchfluss" unit="l/min"/>
<CHANNEL id="128" name="FWS1 Leistung" unit="kW"/>
<CHANNEL id="129" name="FWS1 Pumpe" unit="%"/>
<CHANNEL id="130" name="FWS1 Tempregler" dop="3"/>
<CHANNEL id="131" name="FWS1 D_Regler" dop="3"/>
<CHANNEL id="132" name="FWS1 Basis Regler" unit="%"/>
<CHANNEL id="133" name="FWS1 ZP" dop="0"/>
<CHANNEL id="134" name="FWS1 Tagesm." unit="l"/>
<CHANNEL id="135" name="FWS1 Gesamtm." unit="l" dop="0"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Störung"/>
<CHANNEL id="0" bit="1" name="Stb"/>
<CHANNEL id="0" bit="2" name="NotAus"/>
<CHANNEL id="0" bit="3" name="RLP/PuffP"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="6" name="FS Pellets"/>
<CHANNEL id="0" bit="7" name="Pell Saug"/>
<CHANNEL id="0" bit="8" name="FS Asche"/>
<CHANNEL id="0" bit="9" name="INI Asche"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="12" name="Betriebsmeldung"/>
<CHANNEL id="0" bit="13" name="Oel Out"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="0" bit="21" name="ExtHK vorh"/>
<CHANNEL id="0" bit="22" name="ExtHK_1 vorh"/>
<CHANNEL id="0" bit="23" name="ExtHK_2 vorh"/>
<CHANNEL id="0" bit="24" name="ExtHK_3 vorh"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="ES Run"/>
<CHANNEL id="1" bit="4" name="ES Dir"/>
<CHANNEL id="1" bit="5" name="RA Run"/>
<CHANNEL id="1" bit="6" name="RA Dir"/>
<CHANNEL id="1" bit="7" name="Deckel"/>
<CHANNEL id="1" bit="8" name="OPT1/RA2 Run"/>
<CHANNEL id="1" bit="9" name="OPT1/RA2 Dir"/>
<CHANNEL id="1" bit="10" name="OPT1 Deckel"/>
<CHANNEL id="1" bit="11" name="OPT2/RA3 Run"/>
<CHANNEL id="1" bit="12" name="OPT2/RA3 Dir"/>
<CHANNEL id="1" bit="13" name="OPT2 Deckel"/>
<CHANNEL id="1" bit="14" name="ER Run"/>
<CHANNEL id="1" bit="15" name="AR Run"/>
<CHANNEL id="1" bit="16" name="AA Run"/>
<CHANNEL id="1" bit="17" name="AA Dir"/>
<CHANNEL id="1" bit="18" name="AA Saug"/>
<CHANNEL id="1" bit="19" name="PutzM Run"/>
<CHANNEL id="1" bit="20" name="PutzM Dir"/>
<CHANNEL id="1" bit="21" name="Ahf Run"/>
<CHANNEL id="1" bit="22" name="Ahf Dir"/>
<CHANNEL id="1" bit="23" name="ES2 Run"/>
<CHANNEL id="1" bit="24" name="ES2 Dir"/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="2" bit="24" name="HK-P Poolp"/>
<CHANNEL id="2" bit="25" name="HK-P Primp"/>
<CHANNEL id="2" bit="26" name="HK-P MA"/>
<CHANNEL id="2" bit="27" name="HK-P MZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="SK Aschebox"/>
<CHANNEL id="4" bit="1" name="SK RaDeckel"/>
<CHANNEL id="4" bit="2" name="SK MOp1Deckel"/>
<CHANNEL id="4" bit="3" name="SK Op2Deckel"/>
<CHANNEL id="4" bit="4" name="SK Lager"/>
<CHANNEL id="4" bit="5" name="SK Bruecke"/>
<CHANNEL id="4" bit="6" name="FLP1"/>
<CHANNEL id="4" bit="7" name="FLP2"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="10" name="Pumpe PWT Sek"/>
<CHANNEL id="4" bit="11" name="Use MotAktiv"/>
<CHANNEL id="4" bit="12" name="PB Lastabwurf"/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="DIN_E13"/>
<CHANNEL id="4" bit="15" name="DIN_E14"/>
<CHANNEL id="4" bit="16" name="KaskM A Anf.Ent."/>
<CHANNEL id="4" bit="17" name="KaskM B Anf.Ent."/>
<CHANNEL id="4" bit="18" name="KaskM C Anf.Ent."/>
<CHANNEL id="4" bit="19" name="KaskM D Anf.Ent."/>
<CHANNEL id="4" bit="20" name="KaskM E Anf.Ent."/>
<CHANNEL id="4" bit="21" name="KaskM F Anf.Ent."/>
<CHANNEL id="4" bit="22" name="KaskM G Anf.Ent."/>
<CHANNEL id="4" bit="23" name="KaskM H Anf.Ent."/>
<CHANNEL id="4" bit="24" name="M-AFS FS7 Run"/>
<CHANNEL id="4" bit="25" name="M-AFS FS7 Dir"/>
<CHANNEL id="4" bit="26" name="M-AFS FS8 Run"/>
<CHANNEL id="4" bit="27" name="M-AFS FS8 Dir"/>
<CHANNEL id="4" bit="28" name="SK M-AFS FS7"/>
<CHANNEL id="4" bit="29" name="SK M-AFS FS8"/>
<CHANNEL id="5" bit="0" name="Feuerung aktiv (F2)"/>
<CHANNEL id="5" bit="1" name="Feuerung aktiv (F3)"/>
<CHANNEL id="5" bit="2" name="eCleaner 1 aktiv"/>
<CHANNEL id="5" bit="3" name="eCleaner 2 aktiv"/>
<CHANNEL id="5" bit="4" name="eCleaner AA Run"/>
<CHANNEL id="5" bit="5" name="eCleaner AA Dir"/>
<CHANNEL id="5" bit="8" name="eCleaner RR Run"/>
<CHANNEL id="5" bit="9" name="SK eCleaner 1"/>
<CHANNEL id="5" bit="10" name="SK eCleaner 2"/>
<CHANNEL id="5" bit="11" name="M-AFS FS1 Run"/>
<CHANNEL id="5" bit="12" name="M-AFS FS1 Dir"/>
<CHANNEL id="5" bit="13" name="M-AFS FS2 Run"/>
<CHANNEL id="5" bit="14" name="M-AFS FS2 Dir"/>
<CHANNEL id="5" bit="15" name="M-AFS FS3 Run"/>
<CHANNEL id="5" bit="16" name="M-AFS FS3 Dir"/>
<CHANNEL id="5" bit="17" name="SK M-AFS FS1"/>
<CHANNEL id="5" bit="18" name="SK M-AFS FS2"/>
<CHANNEL id="5" bit="19" name="SK M-AFS FS3"/>
<CHANNEL id="5" bit="20" name="M-AFS FS4 Run"/>
<CHANNEL id="5" bit="21" name="M-AFS FS4 Dir"/>
<CHANNEL id="5" bit="22" name="M-AFS FS5 Run"/>
<CHANNEL id="5" bit="23" name="M-AFS FS5 Dir"/>
<CHANNEL id="5" bit="24" name="M-AFS FS6 Run"/>
<CHANNEL id="5" bit="25" name="M-AFS FS6 Dir"/>
<CHANNEL id="5" bit="26" name="SK M-AFS FS4"/>
<CHANNEL id="5" bit="27" name="SK M-AFS FS5"/>
<CHANNEL id="5" bit="28" name="SK M-AFS FS6"/>
<CHANNEL id="5" bit="29" name="FS Asche Gruppe 2"/>
<CHANNEL id="5" bit="30" name="FS Asche Gruppe 3"/>
<CHANNEL id="5" bit="31" name="FS Asche Gruppe 4"/>
<CHANNEL id="6" bit="0" name="ExtHK Anf"/>
<CHANNEL id="6" bit="1" name="ExtHK_1 Anf"/>
<CHANNEL id="6" bit="2" name="ExtHK_2 Anf"/>
<CHANNEL id="6" bit="3" name="ExtHK_3 Anf"/>
<CHANNEL id="6" bit="4" name="ExtHK Pumpe"/>
<CHANNEL id="6" bit="5" name="ExtHK_1 Pumpe"/>
<CHANNEL id="6" bit="6" name="ExtHK_2 Pumpe"/>
<CHANNEL id="6" bit="7" name="ExtHK_3 Pumpe"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK5 MinLeist"/>
<CHANNEL id="6" bit="13" name="KASK6 MinLeist"/>
<CHANNEL id="6" bit="14" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="17" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="18" name="KASK5 MaxLeist"/>
<CHANNEL id="6" bit="19" name="KASK6 MaxLeist"/>
<CHANNEL id="6" bit="20" name="KASK1 Run"/>
<CHANNEL id="6" bit="21" name="KASK2 Run"/>
<CHANNEL id="6" bit="22" name="KASK3 Run"/>
<CHANNEL id="6" bit="23" name="KASK4 Run"/>
<CHANNEL id="6" bit="24" name="KASK5 Run"/>
<CHANNEL id="6" bit="25" name="KASK6 Run"/>
<CHANNEL id="6" bit="26" name="KASK1 OK"/>
<CHANNEL id="6" bit="27" name="KASK2 OK"/>
<CHANNEL id="6" bit="28" name="KASK3 OK"/>
<CHANNEL id="6" bit="29" name="KASK4 OK"/>
<CHANNEL id="6" bit="30" name="KASK5 OK"/>
<CHANNEL id="6" bit="31" name="KASK6 OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="FwReg P2"/>
<CHANNEL id="7" bit="6" name="FwReg Mi auf"/>
<CHANNEL id="7" bit="7" name="FwReg Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
<CHANNEL id="7" bit="14" name="Vert Run"/>
<CHANNEL id="7" bit="15" name="Vert Dir"/>
<CHANNEL id="7" bit="16" name="Vert Ext Anf"/>
<CHANNEL id="7" bit="17" name="Vert Ini Unten"/>
<CHANNEL id="7" bit="18" name="Vert Ini Oben"/>
<CHANNEL id="7" bit="19" name="Vert Anf Out"/>
<CHANNEL id="7" bit="20" name="Vert Ext Err"/>
<CHANNEL id="7" bit="21" name="RW Run"/>
<CHANNEL id="7" bit="22" name="RW Dir"/>
<CHANNEL id="7" bit="23" name="RW Ext Anf"/>
<CHANNEL id="7" bit="24" name="RW Ini"/>
<CHANNEL id="7" bit="27" name="PwrC P1 OK"/>
<CHANNEL id="7" bit="28" name="PwrC P2 OK"/>
<CHANNEL id="7" bit="29" name="PwrC P3 OK"/>
<CHANNEL id="7" bit="30" name="PwrC Stromgrenze"/>
<CHANNEL id="7" bit="31" name="PwrC PFC OK"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Channel order of a manufacturer DAQ file (KT=Nano.2 32, SW=V14.1HAR.q1).
# Source: IP-HargassnerIntegration.
    "nano2_v14_1_q1": (
        "Nano.2, V14.1HAR.q1 (120 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK" dop="0"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRL" unit="°C"/>
<CHANNEL id="6" name="TRLsoll" unit="°C" dop="0"/>
<CHANNEL id="7" name="Spreizung" unit="°C"/>
<CHANNEL id="8" name="TRG" unit="°C"/>
<CHANNEL id="9" name="SZist" unit="%" dop="0"/>
<CHANNEL id="10" name="SZsoll" unit="%"/>
<CHANNEL id="11" name="TPo" unit="°C"/>
<CHANNEL id="12" name="TPm" unit="°C"/>
<CHANNEL id="13" name="TPu" unit="°C"/>
<CHANNEL id="14" name="Puff Füllgrad" unit="%" dop="0"/>
<CHANNEL id="15" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="16" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="17" name="PuffZustand" dop="0"/>
<CHANNEL id="18" name="Max Anf Kessel" dop="0"/>
<CHANNEL id="19" name="TFW" unit="°C" dop="0"/>
<CHANNEL id="20" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="21" name="ESsoll" unit="%"/>
<CHANNEL id="22" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="23" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="24" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="25" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="26" name="ESRegler" unit="%" dop="0"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%" dop="0"/>
<CHANNEL id="29" name="Programm" dop="0"/>
<CHANNEL id="30" name="Störungs Nr" dop="0"/>
<CHANNEL id="31" name="Max Anf ZenPuf" unit="°C" dop="0"/>
<CHANNEL id="32" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="33" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="34" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="35" name="I Sr" unit="mA" dop="0"/>
<CHANNEL id="36" name="I Rein" unit="mA" dop="0"/>
<CHANNEL id="37" name="BLDC_ES ist" unit="rpm" dop="0"/>
<CHANNEL id="38" name="BLDC_ES soll" unit="rpm" dop="0"/>
<CHANNEL id="39" name="LZ ES seit Füll." unit="Min" dop="0"/>
<CHANNEL id="40" name="LZ ES seit Ent." unit="Min" dop="0"/>
<CHANNEL id="41" name="Anzahl Entasch." dop="0"/>
<CHANNEL id="42" name="Anzahl SR Beweg." dop="0"/>
<CHANNEL id="43" name="Lagerstand" unit="kg" dop="0"/>
<CHANNEL id="44" name="Verbrauchszähler" unit="kg" dop="0"/>
<CHANNEL id="45" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="46" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="47" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="48" name="U_Lambda" unit="mV"/>
<CHANNEL id="49" name="U Netzteil" unit="mV" dop="0"/>
<CHANNEL id="50" name="T Spülung" unit="°C"/>
<CHANNEL id="51" name="BRT" unit="°C"/>
<CHANNEL id="52" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="53" name="TVG" unit="°C"/>
<CHANNEL id="54" name="TVG2" unit="°C"/>
<CHANNEL id="55" name="AIN17" unit="V"/>
<CHANNEL id="56" name="Taus" unit="°C"/>
<CHANNEL id="57" name="TA Gem." unit="°C"/>
<CHANNEL id="58" name="Effizienz" unit="%"/>
<CHANNEL id="59" name="ExtHK Solltmp." unit="°C" dop="0"/>
<CHANNEL id="60" name="TVL_A" unit="°C"/>
<CHANNEL id="61" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="62" name="TRA_A" unit="°C"/>
<CHANNEL id="63" name="TRs_A" unit="°C"/>
<CHANNEL id="64" name="HKZustand_A" dop="0"/>
<CHANNEL id="65" name="FRA Zustand" dop="0"/>
<CHANNEL id="66" name="HKPA Status" dop="0"/>
<CHANNEL id="67" name="TVL_1" unit="°C"/>
<CHANNEL id="68" name="TVLs_1" unit="°C" dop="0"/>
<CHANNEL id="69" name="TRA_1" unit="°C"/>
<CHANNEL id="70" name="TRs_1" unit="°C"/>
<CHANNEL id="71" name="HKZustand_1" dop="0"/>
<CHANNEL id="72" name="FR1 Zustand" dop="0"/>
<CHANNEL id="73" name="HKP1 Status" dop="0"/>
<CHANNEL id="74" name="TVL_2" unit="°C"/>
<CHANNEL id="75" name="TVLs_2" unit="°C" dop="0"/>
<CHANNEL id="76" name="TRA_2" unit="°C"/>
<CHANNEL id="77" name="TRs_2" unit="°C"/>
<CHANNEL id="78" name="HKZustand_2" dop="0"/>
<CHANNEL id="79" name="FR2 Zustand" dop="0"/>
<CHANNEL id="80" name="HKP2 Status" dop="0"/>
<CHANNEL id="81" name="TVL_B" unit="°C"/>
<CHANNEL id="82" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="83" name="TRA_B" unit="°C"/>
<CHANNEL id="84" name="TRs_B" unit="°C"/>
<CHANNEL id="85" name="HKZustand_B" dop="0"/>
<CHANNEL id="86" name="FRB Zustand" dop="0"/>
<CHANNEL id="87" name="HKPB Status" dop="0"/>
<CHANNEL id="88" name="TBA" unit="°C"/>
<CHANNEL id="89" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="90" name="TB1" unit="°C"/>
<CHANNEL id="91" name="TBs_1" unit="°C" dop="0"/>
<CHANNEL id="92" name="TBB" unit="°C"/>
<CHANNEL id="93" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="94" name="HKR Anf" unit="°C"/>
<CHANNEL id="95" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="96" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="97" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="98" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="99" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="100" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="101" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="102" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="103" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="104" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="105" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="106" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="107" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="108" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="109" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="110" name="Anf. HKR15" unit="°C" dop="0"/>
<CHANNEL id="111" name="Wasserdruck" unit="bar" dop="2"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Störung"/>
<CHANNEL id="0" bit="1" name="Stb"/>
<CHANNEL id="0" bit="2" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="RLP/PuffP"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="Es Rein Endl"/>
<CHANNEL id="1" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="2" bit="24" name="HK-P Poolp"/>
<CHANNEL id="2" bit="25" name="HK-P Primp"/>
<CHANNEL id="2" bit="26" name="HK-P MA"/>
<CHANNEL id="2" bit="27" name="HK-P MZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="Aschebox"/>
<CHANNEL id="4" bit="1" name="Netztrafo"/>
<CHANNEL id="4" bit="2" name="Netzrelais"/>
<CHANNEL id="4" bit="4" name="Lagerraum"/>
<CHANNEL id="4" bit="6" name="FLP"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="Spülung Aktiv"/>
<CHANNEL id="4" bit="15" name="ExtHK vorh"/>
<CHANNEL id="4" bit="16" name="ExtHK_2 vorh"/>
<CHANNEL id="4" bit="17" name="ExtHK_3 vorh"/>
<CHANNEL id="6" bit="0" name="ExtHK Anf"/>
<CHANNEL id="6" bit="2" name="ExtHK_2 Anf"/>
<CHANNEL id="6" bit="3" name="ExtHK_3 Anf"/>
<CHANNEL id="6" bit="4" name="ExtHK Pumpe"/>
<CHANNEL id="6" bit="6" name="ExtHK_2 Pumpe"/>
<CHANNEL id="6" bit="7" name="ExtHK_3 Pumpe"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="13" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="14" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK1 Run"/>
<CHANNEL id="6" bit="17" name="KASK2 Run"/>
<CHANNEL id="6" bit="18" name="KASK3 Run"/>
<CHANNEL id="6" bit="19" name="KASK4 Run"/>
<CHANNEL id="6" bit="20" name="KASK1 OK"/>
<CHANNEL id="6" bit="21" name="KASK2 OK"/>
<CHANNEL id="6" bit="22" name="KASK3 OK"/>
<CHANNEL id="6" bit="23" name="KASK4 OK"/>
<CHANNEL id="6" bit="24" name="Kask KWK Out"/>
<CHANNEL id="6" bit="25" name="Kask FW Out"/>
<CHANNEL id="6" bit="26" name="KASK KWK OK"/>
<CHANNEL id="6" bit="27" name="KASK FW OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Derived from a telnet capture. Source: IP-HargassnerIntegration.
    "nano_pk_plus_v14_1_q": (
        "Nano-PK Plus, V14.1HAR.q (121 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK" dop="0"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRL" unit="°C"/>
<CHANNEL id="6" name="TRLsoll" unit="°C" dop="0"/>
<CHANNEL id="7" name="Spreizung" unit="°C"/>
<CHANNEL id="8" name="TRG" unit="°C"/>
<CHANNEL id="9" name="SZist" unit="%" dop="0"/>
<CHANNEL id="10" name="SZsoll" unit="%"/>
<CHANNEL id="11" name="TPo" unit="°C"/>
<CHANNEL id="12" name="TPm" unit="°C"/>
<CHANNEL id="13" name="TPu" unit="°C"/>
<CHANNEL id="14" name="Puff Füllgrad" unit="%" dop="0"/>
<CHANNEL id="15" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="16" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="17" name="PuffZustand" dop="0"/>
<CHANNEL id="18" name="Max Anf Kessel" dop="0"/>
<CHANNEL id="19" name="TFW" unit="°C" dop="0"/>
<CHANNEL id="20" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="21" name="ESsoll" unit="%"/>
<CHANNEL id="22" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="23" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="24" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="25" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="26" name="ESRegler" unit="%" dop="0"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%" dop="0"/>
<CHANNEL id="29" name="Programm" dop="0"/>
<CHANNEL id="30" name="Störungs Nr" dop="0"/>
<CHANNEL id="31" name="Max Anf ZenPuf" unit="°C" dop="0"/>
<CHANNEL id="32" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="33" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="34" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="35" name="I Sr" unit="mA" dop="0"/>
<CHANNEL id="36" name="I Rein" unit="mA" dop="0"/>
<CHANNEL id="37" name="LZ ES seit Füll." unit="Min" dop="0"/>
<CHANNEL id="38" name="LZ ES seit Ent." unit="Min" dop="0"/>
<CHANNEL id="39" name="Anzahl Entasch." dop="0"/>
<CHANNEL id="40" name="Anzahl SR Beweg." dop="0"/>
<CHANNEL id="41" name="Lagerstand" unit="kg" dop="0"/>
<CHANNEL id="42" name="Verbrauchszähler" unit="kg" dop="0"/>
<CHANNEL id="43" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="44" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="45" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="46" name="U_Lambda" unit="mV"/>
<CHANNEL id="47" name="U Netzteil" unit="mV" dop="0"/>
<CHANNEL id="48" name="T Spülung" unit="°C"/>
<CHANNEL id="49" name="BRT" unit="°C"/>
<CHANNEL id="50" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="51" name="TVG" unit="°C"/>
<CHANNEL id="52" name="TVG2" unit="°C"/>
<CHANNEL id="53" name="AIN17" unit="V"/>
<CHANNEL id="54" name="Taus" unit="°C"/>
<CHANNEL id="55" name="TA Gem." unit="°C"/>
<CHANNEL id="56" name="Effizienz" unit="%"/>
<CHANNEL id="57" name="Programm HKM1" dop="0"/>
<CHANNEL id="58" name="ExtHK Solltmp." unit="°C" dop="0"/>
<CHANNEL id="59" name="TVL_A" unit="°C"/>
<CHANNEL id="60" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="61" name="TRA_A" unit="°C"/>
<CHANNEL id="62" name="TRs_A" unit="°C"/>
<CHANNEL id="63" name="HKZustand_A" dop="0"/>
<CHANNEL id="64" name="FRA Zustand" dop="0"/>
<CHANNEL id="65" name="HKPA Status" dop="0"/>
<CHANNEL id="66" name="TVL_1" unit="°C"/>
<CHANNEL id="67" name="TVLs_1" unit="°C" dop="0"/>
<CHANNEL id="68" name="TRA_1" unit="°C"/>
<CHANNEL id="69" name="TRs_1" unit="°C"/>
<CHANNEL id="70" name="HKZustand_1" dop="0"/>
<CHANNEL id="71" name="FR1 Zustand" dop="0"/>
<CHANNEL id="72" name="HKP1 Status" dop="0"/>
<CHANNEL id="73" name="TVL_2" unit="°C"/>
<CHANNEL id="74" name="TVLs_2" unit="°C" dop="0"/>
<CHANNEL id="75" name="TRA_2" unit="°C"/>
<CHANNEL id="76" name="TRs_2" unit="°C"/>
<CHANNEL id="77" name="HKZustand_2" dop="0"/>
<CHANNEL id="78" name="FR2 Zustand" dop="0"/>
<CHANNEL id="79" name="HKP2 Status" dop="0"/>
<CHANNEL id="80" name="TVL_B" unit="°C"/>
<CHANNEL id="81" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="82" name="TRA_B" unit="°C"/>
<CHANNEL id="83" name="TRs_B" unit="°C"/>
<CHANNEL id="84" name="HKZustand_B" dop="0"/>
<CHANNEL id="85" name="FRB Zustand" dop="0"/>
<CHANNEL id="86" name="HKPB Status" dop="0"/>
<CHANNEL id="87" name="TBA" unit="°C"/>
<CHANNEL id="88" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="89" name="TB1" unit="°C"/>
<CHANNEL id="90" name="TBs_1" unit="°C" dop="0"/>
<CHANNEL id="91" name="BoiZustand_1" dop="0"/>
<CHANNEL id="92" name="dummy1" dop="0"/>
<CHANNEL id="93" name="TBB" unit="°C"/>
<CHANNEL id="94" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="95" name="HKR Anf" unit="°C"/>
<CHANNEL id="96" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="97" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="98" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="99" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="100" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="101" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="102" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="103" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="104" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="105" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="106" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="107" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="108" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="109" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="110" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="111" name="Anf. HKR15" unit="°C" dop="0"/>
<CHANNEL id="112" name="Wasserdruck" unit="bar" dop="2"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Störung"/>
<CHANNEL id="0" bit="1" name="Stb"/>
<CHANNEL id="0" bit="2" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="RLP/PuffP"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="Es Rein Endl"/>
<CHANNEL id="1" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="2" bit="24" name="HK-P Poolp"/>
<CHANNEL id="2" bit="25" name="HK-P Primp"/>
<CHANNEL id="2" bit="26" name="HK-P MA"/>
<CHANNEL id="2" bit="27" name="HK-P MZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="Aschebox"/>
<CHANNEL id="4" bit="1" name="Netztrafo"/>
<CHANNEL id="4" bit="2" name="Netzrelais"/>
<CHANNEL id="4" bit="4" name="Lagerraum"/>
<CHANNEL id="4" bit="6" name="FLP"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="Spülung Aktiv"/>
<CHANNEL id="4" bit="15" name="ExtHK vorh"/>
<CHANNEL id="4" bit="16" name="ExtHK_2 vorh"/>
<CHANNEL id="4" bit="17" name="ExtHK_3 vorh"/>
<CHANNEL id="6" bit="0" name="ExtHK Anf"/>
<CHANNEL id="6" bit="2" name="ExtHK_2 Anf"/>
<CHANNEL id="6" bit="3" name="ExtHK_3 Anf"/>
<CHANNEL id="6" bit="4" name="ExtHK Pumpe"/>
<CHANNEL id="6" bit="6" name="ExtHK_2 Pumpe"/>
<CHANNEL id="6" bit="7" name="ExtHK_3 Pumpe"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="13" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="14" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK1 Run"/>
<CHANNEL id="6" bit="17" name="KASK2 Run"/>
<CHANNEL id="6" bit="18" name="KASK3 Run"/>
<CHANNEL id="6" bit="19" name="KASK4 Run"/>
<CHANNEL id="6" bit="20" name="KASK1 OK"/>
<CHANNEL id="6" bit="21" name="KASK2 OK"/>
<CHANNEL id="6" bit="22" name="KASK3 OK"/>
<CHANNEL id="6" bit="23" name="KASK4 OK"/>
<CHANNEL id="6" bit="24" name="Kask KWK Out"/>
<CHANNEL id="6" bit="25" name="Kask FW Out"/>
<CHANNEL id="6" bit="26" name="KASK KWK OK"/>
<CHANNEL id="6" bit="27" name="KASK FW OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Reported for an HG-PK32: room temperature before flow temperature in each heating circuit.
# Source: IP-HargassnerIntegration.
    "pk_v14_1_q1_tra_first": (
        "Nano.2 / Nano-PK, V14.1HAR.q1, variant with 9 status words (121 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK" dop="0"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRL" unit="°C"/>
<CHANNEL id="6" name="TRLsoll" unit="°C" dop="0"/>
<CHANNEL id="7" name="Spreizung" unit="°C"/>
<CHANNEL id="8" name="TRG" unit="°C"/>
<CHANNEL id="9" name="SZist" unit="%" dop="0"/>
<CHANNEL id="10" name="SZsoll" unit="%"/>
<CHANNEL id="11" name="TPo" unit="°C"/>
<CHANNEL id="12" name="TPm" unit="°C"/>
<CHANNEL id="13" name="TPu" unit="°C"/>
<CHANNEL id="14" name="Puff Füllgrad" unit="%" dop="0"/>
<CHANNEL id="15" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="16" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="17" name="PuffZustand" dop="0"/>
<CHANNEL id="18" name="Max Anf Kessel" dop="0"/>
<CHANNEL id="19" name="TFW" unit="°C" dop="0"/>
<CHANNEL id="20" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="21" name="ESsoll" unit="%"/>
<CHANNEL id="22" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="23" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="24" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="25" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="26" name="ESRegler" unit="%" dop="0"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%" dop="0"/>
<CHANNEL id="29" name="Programm" dop="0"/>
<CHANNEL id="30" name="Störungs Nr" dop="0"/>
<CHANNEL id="31" name="Max Anf ZenPuf" unit="°C" dop="0"/>
<CHANNEL id="32" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="33" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="34" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="35" name="I Sr" unit="mA" dop="0"/>
<CHANNEL id="36" name="I Rein" unit="mA" dop="0"/>
<CHANNEL id="37" name="BLDC_ES ist" unit="rpm" dop="0"/>
<CHANNEL id="38" name="BLDC_ES soll" unit="rpm" dop="0"/>
<CHANNEL id="39" name="LZ ES seit Füll." unit="Min" dop="0"/>
<CHANNEL id="40" name="LZ ES seit Ent." unit="Min" dop="0"/>
<CHANNEL id="41" name="Anzahl Entasch." dop="0"/>
<CHANNEL id="42" name="Anzahl SR Beweg." dop="0"/>
<CHANNEL id="43" name="Lagerstand" unit="kg" dop="0"/>
<CHANNEL id="44" name="Verbrauchszähler" unit="kg" dop="0"/>
<CHANNEL id="45" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="46" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="47" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="48" name="U_Lambda" unit="mV"/>
<CHANNEL id="49" name="U Netzteil" unit="mV" dop="0"/>
<CHANNEL id="50" name="T Spülung" unit="°C"/>
<CHANNEL id="51" name="BRT" unit="°C"/>
<CHANNEL id="52" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="53" name="TVG" unit="°C"/>
<CHANNEL id="54" name="TVG2" unit="°C"/>
<CHANNEL id="55" name="AIN17" unit="V"/>
<CHANNEL id="56" name="Taus" unit="°C"/>
<CHANNEL id="57" name="TA Gem." unit="°C"/>
<CHANNEL id="58" name="Effizienz" unit="%"/>
<CHANNEL id="59" name="ExtHK Solltmp." unit="°C" dop="0"/>
<CHANNEL id="60" name="TRA_A" unit="°C"/>
<CHANNEL id="61" name="TVL_A" unit="°C"/>
<CHANNEL id="62" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="63" name="TRs_A" unit="°C"/>
<CHANNEL id="64" name="HKZustand_A" dop="0"/>
<CHANNEL id="65" name="FRA Zustand" dop="0"/>
<CHANNEL id="66" name="HKPA Status" dop="0"/>
<CHANNEL id="67" name="TRA_1" unit="°C"/>
<CHANNEL id="68" name="TVL_1" unit="°C"/>
<CHANNEL id="69" name="TVLs_1" unit="°C" dop="0"/>
<CHANNEL id="70" name="TRs_1" unit="°C"/>
<CHANNEL id="71" name="HKZustand_1" dop="0"/>
<CHANNEL id="72" name="FR1 Zustand" dop="0"/>
<CHANNEL id="73" name="HKP1 Status" dop="0"/>
<CHANNEL id="74" name="TRA_2" unit="°C"/>
<CHANNEL id="75" name="TVL_2" unit="°C"/>
<CHANNEL id="76" name="TVLs_2" unit="°C" dop="0"/>
<CHANNEL id="77" name="TRs_2" unit="°C"/>
<CHANNEL id="78" name="HKZustand_2" dop="0"/>
<CHANNEL id="79" name="FR2 Zustand" dop="0"/>
<CHANNEL id="80" name="HKP2 Status" dop="0"/>
<CHANNEL id="81" name="TRA_B" unit="°C"/>
<CHANNEL id="82" name="TVL_B" unit="°C"/>
<CHANNEL id="83" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="84" name="TRs_B" unit="°C"/>
<CHANNEL id="85" name="HKZustand_B" dop="0"/>
<CHANNEL id="86" name="FRB Zustand" dop="0"/>
<CHANNEL id="87" name="HKPB Status" dop="0"/>
<CHANNEL id="88" name="TBA" unit="°C"/>
<CHANNEL id="89" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="90" name="TBs_1" unit="°C" dop="0"/>
<CHANNEL id="91" name="TB1" unit="°C"/>
<CHANNEL id="92" name="TBB" unit="°C"/>
<CHANNEL id="93" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="94" name="HKR Anf" unit="°C"/>
<CHANNEL id="95" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="96" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="97" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="98" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="99" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="100" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="101" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="102" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="103" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="104" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="105" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="106" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="107" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="108" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="109" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="110" name="Anf. HKR15" unit="°C" dop="0"/>
<CHANNEL id="111" name="Wasserdruck" unit="bar" dop="2"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Störung"/>
<CHANNEL id="0" bit="1" name="Stb"/>
<CHANNEL id="0" bit="2" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="RLP/PuffP"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="Es Rein Endl"/>
<CHANNEL id="1" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="2" bit="24" name="HK-P Poolp"/>
<CHANNEL id="2" bit="25" name="HK-P Primp"/>
<CHANNEL id="2" bit="26" name="HK-P MA"/>
<CHANNEL id="2" bit="27" name="HK-P MZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="Aschebox"/>
<CHANNEL id="4" bit="1" name="Netztrafo"/>
<CHANNEL id="4" bit="2" name="Netzrelais"/>
<CHANNEL id="4" bit="4" name="Lagerraum"/>
<CHANNEL id="4" bit="6" name="FLP"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="Spülung Aktiv"/>
<CHANNEL id="4" bit="15" name="ExtHK vorh"/>
<CHANNEL id="4" bit="16" name="ExtHK_2 vorh"/>
<CHANNEL id="4" bit="17" name="ExtHK_3 vorh"/>
<CHANNEL id="5" bit="0" name="Reserved_5"/>
<CHANNEL id="6" bit="0" name="ExtHK Anf"/>
<CHANNEL id="6" bit="2" name="ExtHK_2 Anf"/>
<CHANNEL id="6" bit="3" name="ExtHK_3 Anf"/>
<CHANNEL id="6" bit="4" name="ExtHK Pumpe"/>
<CHANNEL id="6" bit="6" name="ExtHK_2 Pumpe"/>
<CHANNEL id="6" bit="7" name="ExtHK_3 Pumpe"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="13" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="14" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK1 Run"/>
<CHANNEL id="6" bit="17" name="KASK2 Run"/>
<CHANNEL id="6" bit="18" name="KASK3 Run"/>
<CHANNEL id="6" bit="19" name="KASK4 Run"/>
<CHANNEL id="6" bit="20" name="KASK1 OK"/>
<CHANNEL id="6" bit="21" name="KASK2 OK"/>
<CHANNEL id="6" bit="22" name="KASK3 OK"/>
<CHANNEL id="6" bit="23" name="KASK4 OK"/>
<CHANNEL id="6" bit="24" name="Kask KWK Out"/>
<CHANNEL id="6" bit="25" name="Kask FW Out"/>
<CHANNEL id="6" bit="26" name="KASK KWK OK"/>
<CHANNEL id="6" bit="27" name="KASK FW OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
<CHANNEL id="8" bit="0" name="Reserved_8"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Community contribution. Source: IP-HargassnerIntegration.
    "nano2_v14_1_q1_solar": (
        "Nano.2, V14.1HAR.q with solar and 3 heating circuits (140 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK" dop="0"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRL" unit="°C"/>
<CHANNEL id="6" name="TRLsoll" unit="°C" dop="0"/>
<CHANNEL id="7" name="Spreizung" unit="°C"/>
<CHANNEL id="8" name="TRG" unit="°C"/>
<CHANNEL id="9" name="SZist" unit="%" dop="0"/>
<CHANNEL id="10" name="SZsoll" unit="%"/>
<CHANNEL id="11" name="TPo" unit="°C"/>
<CHANNEL id="12" name="TPm" unit="°C"/>
<CHANNEL id="13" name="TPu" unit="°C"/>
<CHANNEL id="14" name="Puff Füllgrad" unit="%" dop="0"/>
<CHANNEL id="15" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="16" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="17" name="PuffZustand" dop="0"/>
<CHANNEL id="18" name="Max Anf Kessel" dop="0"/>
<CHANNEL id="19" name="TFW" unit="°C" dop="0"/>
<CHANNEL id="20" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="21" name="ESsoll" unit="%"/>
<CHANNEL id="22" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="23" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="24" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="25" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="26" name="ESRegler" unit="%" dop="0"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%" dop="0"/>
<CHANNEL id="29" name="Programm" dop="0"/>
<CHANNEL id="30" name="Störungs Nr" dop="0"/>
<CHANNEL id="31" name="Max Anf ZenPuf" unit="°C" dop="0"/>
<CHANNEL id="32" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="33" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="34" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="35" name="I Sr" unit="mA" dop="0"/>
<CHANNEL id="36" name="I Rein" unit="mA" dop="0"/>
<CHANNEL id="37" name="BLDC_ES ist" unit="rpm" dop="0"/>
<CHANNEL id="38" name="BLDC_ES soll" unit="rpm" dop="0"/>
<CHANNEL id="39" name="LZ ES seit Füll." unit="Min" dop="0"/>
<CHANNEL id="40" name="LZ ES seit Ent." unit="Min" dop="0"/>
<CHANNEL id="41" name="Anzahl Entasch." dop="0"/>
<CHANNEL id="42" name="Anzahl SR Beweg." dop="0"/>
<CHANNEL id="43" name="Lagerstand" unit="kg" dop="0"/>
<CHANNEL id="44" name="Verbrauchszähler" unit="kg" dop="0"/>
<CHANNEL id="45" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="46" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="47" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="48" name="U_Lambda" unit="mV"/>
<CHANNEL id="49" name="U Netzteil" unit="mV" dop="0"/>
<CHANNEL id="50" name="T Spülung" unit="°C"/>
<CHANNEL id="51" name="BRT" unit="°C"/>
<CHANNEL id="52" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="53" name="TVG" unit="°C"/>
<CHANNEL id="54" name="TVG2" unit="°C"/>
<CHANNEL id="55" name="AIN17" unit="V"/>
<CHANNEL id="56" name="Taus" unit="°C"/>
<CHANNEL id="57" name="TA Gem." unit="°C"/>
<CHANNEL id="58" name="Effizienz" unit="%"/>
<CHANNEL id="59" name="Dummy 1" unit="°C"/>
<CHANNEL id="60" name="ExtHK Solltmp." unit="°C" dop="0"/>
<CHANNEL id="61" name="TVL_A" unit="°C"/>
<CHANNEL id="62" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="63" name="TRA_A" unit="°C"/>
<CHANNEL id="64" name="TRs_A" unit="°C"/>
<CHANNEL id="65" name="HKZustand_A" dop="0"/>
<CHANNEL id="66" name="FRA Zustand" dop="0"/>
<CHANNEL id="67" name="HKPA Status" dop="0"/>
<CHANNEL id="68" name="TVL_1" unit="°C"/>
<CHANNEL id="69" name="TVLs_1" unit="°C" dop="0"/>
<CHANNEL id="70" name="TRA_1" unit="°C"/>
<CHANNEL id="71" name="TRs_1" unit="°C"/>
<CHANNEL id="72" name="HKZustand_1" dop="0"/>
<CHANNEL id="73" name="FR1 Zustand" dop="0"/>
<CHANNEL id="74" name="HKP1 Status" dop="0"/>
<CHANNEL id="75" name="TVL_2" unit="°C"/>
<CHANNEL id="76" name="TVLs_2" unit="°C" dop="0"/>
<CHANNEL id="77" name="TRA_2" unit="°C"/>
<CHANNEL id="78" name="TRs_2" unit="°C"/>
<CHANNEL id="79" name="HKZustand_2" dop="0"/>
<CHANNEL id="80" name="FR2 Zustand" dop="0"/>
<CHANNEL id="81" name="HKP2 Status" dop="0"/>
<CHANNEL id="82" name="TVL_B" unit="°C"/>
<CHANNEL id="83" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="84" name="TRA_B" unit="°C"/>
<CHANNEL id="85" name="TRs_B" unit="°C"/>
<CHANNEL id="86" name="HKZustand_B" dop="0"/>
<CHANNEL id="87" name="FRB Zustand" dop="0"/>
<CHANNEL id="88" name="HKPB Status" dop="0"/>
<CHANNEL id="89" name="Dummy 2" unit="°C"/>
<CHANNEL id="90" name="Dummy 3" unit="°C"/>
<CHANNEL id="91" name="TBA" unit="°C"/>
<CHANNEL id="92" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="93" name="TB1" unit="°C"/>
<CHANNEL id="94" name="TBs_1" unit="°C" dop="0"/>
<CHANNEL id="95" name="BoiZustand_1" dop="0"/>
<CHANNEL id="96" name="TBB" unit="°C"/>
<CHANNEL id="97" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="98" name="HKR Anf" unit="°C"/>
<CHANNEL id="99" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="100" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="101" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="102" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="103" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="104" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="105" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="106" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="107" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="108" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="109" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="110" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="111" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="112" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="113" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="114" name="Anf. HKR15" unit="°C" dop="0"/>
<CHANNEL id="115" name="DiffR3TWq" unit="°C"/>
<CHANNEL id="116" name="Solar DiffR3 K1" dop="0"/>
<CHANNEL id="117" name="Solar DiffR3 K2" dop="0"/>
<CHANNEL id="118" name="Solar DiffR3TDiff1" unit="°C"/>
<CHANNEL id="119" name="Solar DiffR3TDiff2" unit="°C"/>
<CHANNEL id="120" name="Solar DiffR3 P1" unit="%" dop="0"/>
<CHANNEL id="121" name="Solar DiffR3 P2" unit="%" dop="0"/>
<CHANNEL id="122" name="Solar DiffR3 P3" unit="%" dop="0"/>
<CHANNEL id="123" name="Solar DiffR3 P1 Reg." unit="%" dop="0"/>
<CHANNEL id="124" name="DiffR3 WMZ_Ges" unit="kWh"/>
<CHANNEL id="125" name="DiffR3 WMZ_Tag" unit="kWh"/>
<CHANNEL id="126" name="DiffR3 WMZ_Moment" unit="kW"/>
<CHANNEL id="127" name="UsePos" dop="0"/>
<CHANNEL id="128" name="AUPSoll" unit="mm"/>
<CHANNEL id="129" name="AUPIst" unit="mm"/>
<CHANNEL id="130" name="AUPStrom" unit="mA"/>
<CHANNEL id="131" name="Wasserdruck" unit="bar" dop="2"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Störung"/>
<CHANNEL id="0" bit="1" name="Stb"/>
<CHANNEL id="0" bit="2" name="Füllstand"/>
<CHANNEL id="0" bit="3" name="RLP/PuffP"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="Es Rein Endl"/>
<CHANNEL id="1" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="2" bit="24" name="HK-P Poolp"/>
<CHANNEL id="2" bit="25" name="HK-P Primp"/>
<CHANNEL id="2" bit="26" name="HK-P MA"/>
<CHANNEL id="2" bit="27" name="HK-P MZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="Aschebox"/>
<CHANNEL id="4" bit="1" name="Netztrafo"/>
<CHANNEL id="4" bit="2" name="Netzrelais"/>
<CHANNEL id="4" bit="4" name="Lagerraum"/>
<CHANNEL id="4" bit="6" name="FLP"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="Spülung Aktiv"/>
<CHANNEL id="4" bit="15" name="ExtHK vorh"/>
<CHANNEL id="4" bit="16" name="ExtHK_2 vorh"/>
<CHANNEL id="4" bit="17" name="ExtHK_3 vorh"/>
<CHANNEL id="6" bit="0" name="ExtHK Anf"/>
<CHANNEL id="6" bit="2" name="ExtHK_2 Anf"/>
<CHANNEL id="6" bit="3" name="ExtHK_3 Anf"/>
<CHANNEL id="6" bit="4" name="ExtHK Pumpe"/>
<CHANNEL id="6" bit="6" name="ExtHK_2 Pumpe"/>
<CHANNEL id="6" bit="7" name="ExtHK_3 Pumpe"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="13" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="14" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK1 Run"/>
<CHANNEL id="6" bit="17" name="KASK2 Run"/>
<CHANNEL id="6" bit="18" name="KASK3 Run"/>
<CHANNEL id="6" bit="19" name="KASK4 Run"/>
<CHANNEL id="6" bit="20" name="KASK1 OK"/>
<CHANNEL id="6" bit="21" name="KASK2 OK"/>
<CHANNEL id="6" bit="22" name="KASK3 OK"/>
<CHANNEL id="6" bit="23" name="KASK4 OK"/>
<CHANNEL id="6" bit="24" name="Kask KWK Out"/>
<CHANNEL id="6" bit="25" name="Kask FW Out"/>
<CHANNEL id="6" bit="26" name="KASK KWK OK"/>
<CHANNEL id="6" bit="27" name="KASK FW OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Community contribution, three placeholder positions are estimated. Source: IP-HargassnerIntegration.
    "nano2_v14_1_q_zuspuf_aup": (
        "Nano.2, V14.1HAR.q with auxiliary buffer and AUP (155 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK" dop="0"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRL" unit="°C"/>
<CHANNEL id="6" name="TRLsoll" unit="°C" dop="0"/>
<CHANNEL id="7" name="Spreizung" unit="°C"/>
<CHANNEL id="8" name="TRG" unit="°C"/>
<CHANNEL id="9" name="SZist" unit="%" dop="0"/>
<CHANNEL id="10" name="SZsoll" unit="%"/>
<CHANNEL id="11" name="TPo" unit="°C"/>
<CHANNEL id="12" name="TPm" unit="°C"/>
<CHANNEL id="13" name="TPu" unit="°C"/>
<CHANNEL id="14" name="Puff Füllgrad" unit="%" dop="0"/>
<CHANNEL id="15" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="16" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="17" name="PuffZustand" dop="0"/>
<CHANNEL id="18" name="Max Anf Kessel" dop="0"/>
<CHANNEL id="19" name="TFW" unit="°C" dop="0"/>
<CHANNEL id="20" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="21" name="ESsoll" unit="%"/>
<CHANNEL id="22" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="23" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="24" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="25" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="26" name="ESRegler" unit="%" dop="0"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%" dop="0"/>
<CHANNEL id="29" name="Programm" dop="0"/>
<CHANNEL id="30" name="Störungs Nr" dop="0"/>
<CHANNEL id="31" name="Max Anf ZenPuf" unit="°C" dop="0"/>
<CHANNEL id="32" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="33" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="34" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="35" name="I Sr" unit="mA" dop="0"/>
<CHANNEL id="36" name="I Rein" unit="mA" dop="0"/>
<CHANNEL id="37" name="LZ ES seit Füll." unit="Min" dop="0"/>
<CHANNEL id="38" name="LZ ES seit Ent." unit="Min" dop="0"/>
<CHANNEL id="39" name="Anzahl Entasch." dop="0"/>
<CHANNEL id="40" name="Anzahl SR Beweg." dop="0"/>
<CHANNEL id="41" name="Lagerstand" unit="kg" dop="0"/>
<CHANNEL id="42" name="Verbrauchszähler" unit="kg" dop="0"/>
<CHANNEL id="43" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="44" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="45" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="46" name="U_Lambda" unit="mV"/>
<CHANNEL id="47" name="U Netzteil" unit="mV" dop="0"/>
<CHANNEL id="48" name="T Spülung" unit="°C"/>
<CHANNEL id="49" name="BRT" unit="°C"/>
<CHANNEL id="50" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="51" name="TVG" unit="°C"/>
<CHANNEL id="52" name="TVG2" unit="°C"/>
<CHANNEL id="53" name="AIN17" unit="V"/>
<CHANNEL id="54" name="Taus" unit="°C"/>
<CHANNEL id="55" name="TA Gem." unit="°C"/>
<CHANNEL id="56" name="Effizienz" unit="%"/>
<CHANNEL id="57" name="Programm HKM1" dop="0"/>
<CHANNEL id="58" name="ExtHK Solltmp." unit="°C" dop="0"/>
<CHANNEL id="59" name="ExtHK_2 Solltmp." unit="°C" dop="0"/>
<CHANNEL id="60" name="dummy1" dop="0"/>
<CHANNEL id="61" name="TVL_A" unit="°C"/>
<CHANNEL id="62" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="63" name="TRA_A" unit="°C"/>
<CHANNEL id="64" name="TRs_A" unit="°C"/>
<CHANNEL id="65" name="HKZustand_A" dop="0"/>
<CHANNEL id="66" name="FRA Zustand" dop="0"/>
<CHANNEL id="67" name="HKPA Status" dop="0"/>
<CHANNEL id="68" name="TVL_1" unit="°C"/>
<CHANNEL id="69" name="TVLs_1" unit="°C" dop="0"/>
<CHANNEL id="70" name="TRA_1" unit="°C"/>
<CHANNEL id="71" name="TRs_1" unit="°C"/>
<CHANNEL id="72" name="HKZustand_1" dop="0"/>
<CHANNEL id="73" name="FR1 Zustand" dop="0"/>
<CHANNEL id="74" name="HKP1 Status" dop="0"/>
<CHANNEL id="75" name="TVL_2" unit="°C"/>
<CHANNEL id="76" name="TVLs_2" unit="°C" dop="0"/>
<CHANNEL id="77" name="TRA_2" unit="°C"/>
<CHANNEL id="78" name="TRs_2" unit="°C"/>
<CHANNEL id="79" name="HKZustand_2" dop="0"/>
<CHANNEL id="80" name="FR2 Zustand" dop="0"/>
<CHANNEL id="81" name="HKP2 Status" dop="0"/>
<CHANNEL id="82" name="TVL_3" unit="°C"/>
<CHANNEL id="83" name="TVLs_3" unit="°C" dop="0"/>
<CHANNEL id="84" name="TRA_3" unit="°C"/>
<CHANNEL id="85" name="TRs_3" unit="°C"/>
<CHANNEL id="86" name="HKZustand_3" dop="0"/>
<CHANNEL id="87" name="FR3 Zustand" dop="0"/>
<CHANNEL id="88" name="HKP3 Status" dop="0"/>
<CHANNEL id="89" name="TVL_4" unit="°C"/>
<CHANNEL id="90" name="TVLs_4" unit="°C" dop="0"/>
<CHANNEL id="91" name="TRA_4" unit="°C"/>
<CHANNEL id="92" name="TRs_4" unit="°C"/>
<CHANNEL id="93" name="HKZustand_4" dop="0"/>
<CHANNEL id="94" name="FR4 Zustand" dop="0"/>
<CHANNEL id="95" name="HKP4 Status" dop="0"/>
<CHANNEL id="96" name="TVL_B" unit="°C"/>
<CHANNEL id="97" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="98" name="TRA_B" unit="°C"/>
<CHANNEL id="99" name="TRs_B" unit="°C"/>
<CHANNEL id="100" name="HKZustand_B" dop="0"/>
<CHANNEL id="101" name="FRB Zustand" dop="0"/>
<CHANNEL id="102" name="HKPB Status" dop="0"/>
<CHANNEL id="103" name="TBA" unit="°C"/>
<CHANNEL id="104" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="105" name="TB1" unit="°C"/>
<CHANNEL id="106" name="TBs_1" unit="°C" dop="0"/>
<CHANNEL id="107" name="BoiZustand_1" dop="0"/>
<CHANNEL id="108" name="dummy2" dop="0"/>
<CHANNEL id="109" name="TB2" unit="°C"/>
<CHANNEL id="110" name="TBs_2" unit="°C" dop="0"/>
<CHANNEL id="111" name="BoiZustand_2" dop="0"/>
<CHANNEL id="112" name="dummy3" dop="0"/>
<CHANNEL id="113" name="TBB" unit="°C"/>
<CHANNEL id="114" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="115" name="HKR Anf" unit="°C"/>
<CHANNEL id="116" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="117" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="118" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="119" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="120" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="121" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="122" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="123" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="124" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="125" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="126" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="127" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="128" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="129" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="130" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="131" name="Anf. HKR15" unit="°C" dop="0"/>
<CHANNEL id="132" name="UsePos" dop="0"/>
<CHANNEL id="133" name="AUPSoll" unit="mm"/>
<CHANNEL id="134" name="AUPIst" unit="mm"/>
<CHANNEL id="135" name="AUPStrom" unit="mA"/>
<CHANNEL id="136" name="TPO_ZusPuf1" unit="°C"/>
<CHANNEL id="137" name="TPM_ZusPuf1" unit="°C"/>
<CHANNEL id="138" name="TPU_ZusPuf1" unit="°C"/>
<CHANNEL id="139" name="Pfg_ZusPuf1" unit="%" dop="0"/>
<CHANNEL id="140" name="Pumpe_ZusPuf1" dop="0"/>
<CHANNEL id="141" name="ZusPuf1_soll oben" unit="°C" dop="0"/>
<CHANNEL id="142" name="ZusPuf1_soll unten" unit="°C" dop="0"/>
<CHANNEL id="143" name="ZusPuf1 Zustand" dop="0"/>
<CHANNEL id="144" name="Max Anf ZusPuf1" unit="°C" dop="0"/>
<CHANNEL id="145" name="dummy4" dop="0"/>
<CHANNEL id="146" name="Wasserdruck" unit="bar" dop="2"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Störung"/>
<CHANNEL id="0" bit="1" name="Stb"/>
<CHANNEL id="0" bit="2" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="RLP/PuffP"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="Es Rein Endl"/>
<CHANNEL id="1" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="2" bit="24" name="HK-P Poolp"/>
<CHANNEL id="2" bit="25" name="HK-P Primp"/>
<CHANNEL id="2" bit="26" name="HK-P MA"/>
<CHANNEL id="2" bit="27" name="HK-P MZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="Aschebox"/>
<CHANNEL id="4" bit="1" name="Netztrafo"/>
<CHANNEL id="4" bit="2" name="Netzrelais"/>
<CHANNEL id="4" bit="4" name="Lagerraum"/>
<CHANNEL id="4" bit="6" name="FLP"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="Spülung Aktiv"/>
<CHANNEL id="4" bit="15" name="ExtHK vorh"/>
<CHANNEL id="4" bit="16" name="ExtHK_2 vorh"/>
<CHANNEL id="4" bit="17" name="ExtHK_3 vorh"/>
<CHANNEL id="6" bit="0" name="ExtHK Anf"/>
<CHANNEL id="6" bit="2" name="ExtHK_2 Anf"/>
<CHANNEL id="6" bit="3" name="ExtHK_3 Anf"/>
<CHANNEL id="6" bit="4" name="ExtHK Pumpe"/>
<CHANNEL id="6" bit="6" name="ExtHK_2 Pumpe"/>
<CHANNEL id="6" bit="7" name="ExtHK_3 Pumpe"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="13" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="14" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK1 Run"/>
<CHANNEL id="6" bit="17" name="KASK2 Run"/>
<CHANNEL id="6" bit="18" name="KASK3 Run"/>
<CHANNEL id="6" bit="19" name="KASK4 Run"/>
<CHANNEL id="6" bit="20" name="KASK1 OK"/>
<CHANNEL id="6" bit="21" name="KASK2 OK"/>
<CHANNEL id="6" bit="22" name="KASK3 OK"/>
<CHANNEL id="6" bit="23" name="KASK4 OK"/>
<CHANNEL id="6" bit="24" name="Kask KWK Out"/>
<CHANNEL id="6" bit="25" name="Kask FW Out"/>
<CHANNEL id="6" bit="26" name="KASK KWK OK"/>
<CHANNEL id="6" bit="27" name="KASK FW OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Community contribution. Source: IP-HargassnerIntegration.
    "nano_pk_v14_0_q": (
        "Nano-PK / HSV, V14.0HAR.q (120 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK" dop="0"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRL" unit="°C"/>
<CHANNEL id="6" name="TRLsoll" unit="°C" dop="0"/>
<CHANNEL id="7" name="Spreizung" unit="°C"/>
<CHANNEL id="8" name="TRG" unit="°C"/>
<CHANNEL id="9" name="SZist" unit="%" dop="0"/>
<CHANNEL id="10" name="SZsoll" unit="%"/>
<CHANNEL id="11" name="TPo" unit="°C"/>
<CHANNEL id="12" name="TPm" unit="°C"/>
<CHANNEL id="13" name="TPu" unit="°C"/>
<CHANNEL id="14" name="Puff Fuellgrad" unit="%" dop="0"/>
<CHANNEL id="15" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="16" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="17" name="PuffZustand" dop="0"/>
<CHANNEL id="18" name="Max Anf Kessel" dop="0"/>
<CHANNEL id="19" name="TFW" unit="°C" dop="0"/>
<CHANNEL id="20" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="21" name="ESsoll" unit="%"/>
<CHANNEL id="22" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="23" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="24" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="25" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="26" name="ESRegler" unit="%" dop="0"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%" dop="0"/>
<CHANNEL id="29" name="Programm" dop="0"/>
<CHANNEL id="30" name="Storungs Nr" dop="0"/>
<CHANNEL id="31" name="Max Anf ZenPuf" unit="°C" dop="0"/>
<CHANNEL id="32" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="33" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="34" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="35" name="I Sr" unit="mA" dop="0"/>
<CHANNEL id="36" name="I Rein" unit="mA" dop="0"/>
<CHANNEL id="37" name="LZ ES seit Fuell." unit="Min" dop="0"/>
<CHANNEL id="38" name="LZ ES seit Ent." unit="Min" dop="0"/>
<CHANNEL id="39" name="Anzahl Entasch." dop="0"/>
<CHANNEL id="40" name="Anzahl SR Beweg." dop="0"/>
<CHANNEL id="41" name="Lagerstand" unit="kg" dop="0"/>
<CHANNEL id="42" name="Verbrauchszaehler" unit="kg" dop="0"/>
<CHANNEL id="43" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="44" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="45" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="46" name="U_Lambda" unit="mV"/>
<CHANNEL id="47" name="U Netzteil" unit="mV" dop="0"/>
<CHANNEL id="48" name="T Spuelung" unit="°C"/>
<CHANNEL id="49" name="BRT" unit="°C"/>
<CHANNEL id="50" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="51" name="TVG" unit="°C"/>
<CHANNEL id="52" name="TVG2" unit="°C"/>
<CHANNEL id="53" name="AIN17" unit="V"/>
<CHANNEL id="54" name="Taus" unit="°C"/>
<CHANNEL id="55" name="TA Gem." unit="°C"/>
<CHANNEL id="56" name="Effizienz" unit="%"/>
<CHANNEL id="57" name="ExtHK Solltmp." unit="°C" dop="0"/>
<CHANNEL id="58" name="TVL_A" unit="°C"/>
<CHANNEL id="59" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="60" name="TRA_A" unit="°C"/>
<CHANNEL id="61" name="TRs_A" unit="°C"/>
<CHANNEL id="62" name="HKZustand_A" dop="0"/>
<CHANNEL id="63" name="FRA Zustand" dop="0"/>
<CHANNEL id="64" name="HKPA Status" dop="0"/>
<CHANNEL id="65" name="HK1 Status" dop="0"/>
<CHANNEL id="66" name="TVL_1" unit="°C"/>
<CHANNEL id="67" name="TVLs_1" unit="°C" dop="0"/>
<CHANNEL id="68" name="TRA_1" unit="°C"/>
<CHANNEL id="69" name="TRs_1" unit="°C"/>
<CHANNEL id="70" name="HKZustand_1" dop="0"/>
<CHANNEL id="71" name="FR1 Zustand" dop="0"/>
<CHANNEL id="72" name="HKP1 Status" dop="0"/>
<CHANNEL id="73" name="TVL_2" unit="°C"/>
<CHANNEL id="74" name="TVLs_2" unit="°C" dop="0"/>
<CHANNEL id="75" name="TRA_2" unit="°C"/>
<CHANNEL id="76" name="TRs_2" unit="°C"/>
<CHANNEL id="77" name="HKZustand_2" dop="0"/>
<CHANNEL id="78" name="FR2 Zustand" dop="0"/>
<CHANNEL id="79" name="HKP2 Status" dop="0"/>
<CHANNEL id="80" name="TVL_B" unit="°C"/>
<CHANNEL id="81" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="82" name="TRA_B" unit="°C"/>
<CHANNEL id="83" name="TRs_B" unit="°C"/>
<CHANNEL id="84" name="HKZustand_B" dop="0"/>
<CHANNEL id="85" name="FRB Zustand" dop="0"/>
<CHANNEL id="86" name="HKPB Status" dop="0"/>
<CHANNEL id="87" name="TBA" unit="°C"/>
<CHANNEL id="88" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="89" name="TB1" unit="°C"/>
<CHANNEL id="90" name="TBs_1" unit="°C" dop="0"/>
<CHANNEL id="91" name="BoiZustand_1" dop="0"/>
<CHANNEL id="92" name="TBB" unit="°C"/>
<CHANNEL id="93" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="94" name="HKR Anf" unit="°C"/>
<CHANNEL id="95" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="96" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="97" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="98" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="99" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="100" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="101" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="102" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="103" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="104" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="105" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="106" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="107" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="108" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="109" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="110" name="Anf. HKR15" unit="°C" dop="0"/>
<CHANNEL id="111" name="Wasserdruck" unit="bar" dop="2"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Stoerung"/>
<CHANNEL id="0" bit="1" name="Stb"/>
<CHANNEL id="0" bit="2" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="RLP/PuffP"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="Es Rein Endl"/>
<CHANNEL id="1" bit="13" name="sAS Anf Fuell"/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="2" bit="24" name="HK-P Poolp"/>
<CHANNEL id="2" bit="25" name="HK-P Primp"/>
<CHANNEL id="2" bit="26" name="HK-P MA"/>
<CHANNEL id="2" bit="27" name="HK-P MZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="Aschebox"/>
<CHANNEL id="4" bit="1" name="Netztrafo"/>
<CHANNEL id="4" bit="2" name="Netzrelais"/>
<CHANNEL id="4" bit="4" name="Lagerraum"/>
<CHANNEL id="4" bit="6" name="FLP"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="Spuelung Aktiv"/>
<CHANNEL id="4" bit="15" name="ExtHK vorh"/>
<CHANNEL id="4" bit="16" name="ExtHK_2 vorh"/>
<CHANNEL id="4" bit="17" name="ExtHK_3 vorh"/>
<CHANNEL id="6" bit="0" name="ExtHK Anf"/>
<CHANNEL id="6" bit="2" name="ExtHK_2 Anf"/>
<CHANNEL id="6" bit="3" name="ExtHK_3 Anf"/>
<CHANNEL id="6" bit="4" name="ExtHK Pumpe"/>
<CHANNEL id="6" bit="6" name="ExtHK_2 Pumpe"/>
<CHANNEL id="6" bit="7" name="ExtHK_3 Pumpe"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="13" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="14" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK1 Run"/>
<CHANNEL id="6" bit="17" name="KASK2 Run"/>
<CHANNEL id="6" bit="18" name="KASK3 Run"/>
<CHANNEL id="6" bit="19" name="KASK4 Run"/>
<CHANNEL id="6" bit="20" name="KASK1 OK"/>
<CHANNEL id="6" bit="21" name="KASK2 OK"/>
<CHANNEL id="6" bit="22" name="KASK3 OK"/>
<CHANNEL id="6" bit="23" name="KASK4 OK"/>
<CHANNEL id="6" bit="24" name="Kask KWK Out"/>
<CHANNEL id="6" bit="25" name="Kask FW Out"/>
<CHANNEL id="6" bit="26" name="KASK KWK OK"/>
<CHANNEL id="6" bit="27" name="KASK FW OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Source: nano_pk.
    "nano_pk_v14_0_o3": (
        "Nano-PK, V14.0o3 (113 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK" dop="0"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C" dop="0"/>
<CHANNEL id="5" name="TRL" unit="°C"/>
<CHANNEL id="6" name="TRLsoll" unit="°C" dop="0"/>
<CHANNEL id="7" name="Spreizung" unit="°C"/>
<CHANNEL id="8" name="TRG" unit="°C"/>
<CHANNEL id="9" name="SZist" unit="%" dop="0"/>
<CHANNEL id="10" name="SZsoll" unit="%"/>
<CHANNEL id="11" name="TPo" unit="°C"/>
<CHANNEL id="12" name="TPm" unit="°C"/>
<CHANNEL id="13" name="TPu" unit="°C"/>
<CHANNEL id="14" name="Puff Füllgrad" unit="%" dop="0"/>
<CHANNEL id="15" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="16" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="17" name="PuffZustand" dop="0"/>
<CHANNEL id="18" name="Max Anf Kessel" dop="0"/>
<CHANNEL id="19" name="TFW" unit="°C" dop="0"/>
<CHANNEL id="20" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="21" name="ESsoll" unit="%"/>
<CHANNEL id="22" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="23" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="24" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="25" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="26" name="ESRegler" unit="%" dop="0"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%" dop="0"/>
<CHANNEL id="29" name="Programm" dop="0"/>
<CHANNEL id="30" name="Störungs Nr" dop="0"/>
<CHANNEL id="31" name="Max Anf ZenPuf" unit="°C" dop="0"/>
<CHANNEL id="32" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="33" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="34" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="35" name="I Sr" unit="mA" dop="0"/>
<CHANNEL id="36" name="I Rein" unit="mA" dop="0"/>
<CHANNEL id="37" name="LZ ES seit Füll." unit="Min" dop="0"/>
<CHANNEL id="38" name="LZ ES seit Ent." unit="Min" dop="0"/>
<CHANNEL id="39" name="Anzahl Entasch." dop="0"/>
<CHANNEL id="40" name="Anzahl SR Beweg." dop="0"/>
<CHANNEL id="41" name="Lagerstand" unit="kg" dop="0"/>
<CHANNEL id="42" name="Verbrauchszähler" unit="kg" dop="0"/>
<CHANNEL id="43" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="44" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="45" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="46" name="U_Lambda" unit="mV"/>
<CHANNEL id="47" name="U Netzteil" unit="mV" dop="0"/>
<CHANNEL id="48" name="T Spülung" unit="°C"/>
<CHANNEL id="49" name="BRT" unit="°C"/>
<CHANNEL id="50" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="51" name="TVG" unit="°C"/>
<CHANNEL id="52" name="TVG2" unit="°C"/>
<CHANNEL id="53" name="AIN17" unit="V"/>
<CHANNEL id="54" name="Taus" unit="°C"/>
<CHANNEL id="55" name="TA Gem." unit="°C"/>
<CHANNEL id="56" name="Ext.HK Soll" unit="°C" dop="0"/>
<CHANNEL id="57" name="TVL_A" unit="°C"/>
<CHANNEL id="58" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="59" name="TRA_A" unit="°C"/>
<CHANNEL id="60" name="TRs_A" unit="°C"/>
<CHANNEL id="61" name="HKZustand_A" dop="0"/>
<CHANNEL id="62" name="FRA Zustand" dop="0"/>
<CHANNEL id="63" name="TVL_1" unit="°C"/>
<CHANNEL id="64" name="TVLs_1" unit="°C" dop="0"/>
<CHANNEL id="65" name="TRA_1" unit="°C"/>
<CHANNEL id="66" name="TRs_1" unit="°C"/>
<CHANNEL id="67" name="HKZustand_1" dop="0"/>
<CHANNEL id="68" name="FR1 Zustand" dop="0"/>
<CHANNEL id="69" name="TVL_2" unit="°C"/>
<CHANNEL id="70" name="TVLs_2" unit="°C" dop="0"/>
<CHANNEL id="71" name="TRA_2" unit="°C"/>
<CHANNEL id="72" name="TRs_2" unit="°C"/>
<CHANNEL id="73" name="HKZustand_2" dop="0"/>
<CHANNEL id="74" name="FR2 Zustand" dop="0"/>
<CHANNEL id="75" name="TVL_B" unit="°C"/>
<CHANNEL id="76" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="77" name="TRA_B" unit="°C"/>
<CHANNEL id="78" name="TRs_B" unit="°C"/>
<CHANNEL id="79" name="HKZustand_B" dop="0"/>
<CHANNEL id="80" name="FRB Zustand" dop="0"/>
<CHANNEL id="81" name="TBA" unit="°C"/>
<CHANNEL id="82" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="83" name="TB1" unit="°C"/>
<CHANNEL id="84" name="TBs_1" unit="°C" dop="0"/>
<CHANNEL id="85" name="BoiZustand_1" dop="0"/>
<CHANNEL id="86" name="TBB" unit="°C"/>
<CHANNEL id="87" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="88" name="HKR Anf" unit="°C"/>
<CHANNEL id="89" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="90" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="91" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="92" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="93" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="94" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="95" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="96" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="97" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="98" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="99" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="100" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="101" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="102" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="103" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="104" name="Anf. HKR15" unit="°C" dop="0"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Störung"/>
<CHANNEL id="0" bit="1" name="Stb"/>
<CHANNEL id="0" bit="2" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="RLP/PuffP"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="Es Rein Endl"/>
<CHANNEL id="1" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="Aschebox"/>
<CHANNEL id="4" bit="1" name="Netztrafo"/>
<CHANNEL id="4" bit="2" name="Netzrelais"/>
<CHANNEL id="4" bit="4" name="Lagerraum"/>
<CHANNEL id="4" bit="6" name="FLP"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="Spülung Aktiv"/>
<CHANNEL id="6" bit="0" name="EHK Anf"/>
<CHANNEL id="6" bit="2" name="EHK Anf2"/>
<CHANNEL id="6" bit="3" name="EHK Anf3"/>
<CHANNEL id="6" bit="4" name="EHKP"/>
<CHANNEL id="6" bit="6" name="EHKP2"/>
<CHANNEL id="6" bit="7" name="EHKP3"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="13" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="14" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK1 Run"/>
<CHANNEL id="6" bit="17" name="KASK2 Run"/>
<CHANNEL id="6" bit="18" name="KASK3 Run"/>
<CHANNEL id="6" bit="19" name="KASK4 Run"/>
<CHANNEL id="6" bit="20" name="KASK1 OK"/>
<CHANNEL id="6" bit="21" name="KASK2 OK"/>
<CHANNEL id="6" bit="22" name="KASK3 OK"/>
<CHANNEL id="6" bit="23" name="KASK4 OK"/>
<CHANNEL id="6" bit="24" name="Kask KWK Out"/>
<CHANNEL id="6" bit="25" name="Kask FW Out"/>
<CHANNEL id="6" bit="26" name="KASK KWK OK"/>
<CHANNEL id="6" bit="27" name="KASK FW OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Source: nano_pk.
    "nano_pk_v14_0_n2": (
        "Nano-PK, V14.0n2 (135 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK" dop="0"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C" dop="0"/>
<CHANNEL id="5" name="TRL" unit="°C"/>
<CHANNEL id="6" name="TRLsoll" unit="°C" dop="0"/>
<CHANNEL id="7" name="Spreizung" unit="°C"/>
<CHANNEL id="8" name="TRG" unit="°C"/>
<CHANNEL id="9" name="SZist" unit="%" dop="0"/>
<CHANNEL id="10" name="SZsoll" unit="%"/>
<CHANNEL id="11" name="TPo" unit="°C"/>
<CHANNEL id="12" name="TPm" unit="°C"/>
<CHANNEL id="13" name="TPu" unit="°C"/>
<CHANNEL id="14" name="Puff Füllgrad" unit="%" dop="0"/>
<CHANNEL id="15" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="16" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="17" name="PuffZustand" dop="0"/>
<CHANNEL id="18" name="Höchste Anf" dop="0"/>
<CHANNEL id="19" name="TFW" unit="°C" dop="0"/>
<CHANNEL id="20" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="21" name="ESsoll" unit="%"/>
<CHANNEL id="22" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="23" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="24" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="25" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="26" name="ESRegler" unit="%" dop="0"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%" dop="0"/>
<CHANNEL id="29" name="Programm" dop="0"/>
<CHANNEL id="30" name="Störungs Nr" dop="0"/>
<CHANNEL id="31" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="32" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="33" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="34" name="I Sr" unit="mA" dop="0"/>
<CHANNEL id="35" name="I Rein" unit="mA" dop="0"/>
<CHANNEL id="36" name="BLDC_ES ist" unit="rpm" dop="0"/>
<CHANNEL id="37" name="BLDC_ES soll" unit="rpm" dop="0"/>
<CHANNEL id="38" name="LZ ES seit Füll." unit="Min" dop="0"/>
<CHANNEL id="39" name="LZ ES seit Ent." unit="Min" dop="0"/>
<CHANNEL id="40" name="Anzahl Entasch." dop="0"/>
<CHANNEL id="41" name="Anzahl SR Beweg." dop="0"/>
<CHANNEL id="42" name="Lagerstand" unit="kg" dop="0"/>
<CHANNEL id="43" name="Verbrauchszähler" unit="kg" dop="0"/>
<CHANNEL id="44" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="45" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="46" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="47" name="U_Lambda" unit="mV"/>
<CHANNEL id="48" name="U Netzteil" unit="mV" dop="0"/>
<CHANNEL id="49" name="T Spülung" unit="°C"/>
<CHANNEL id="50" name="BRT" unit="°C"/>
<CHANNEL id="51" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="52" name="TVG" unit="°C"/>
<CHANNEL id="53" name="TVG2" unit="°C"/>
<CHANNEL id="54" name="AIN17" unit="V"/>
<CHANNEL id="55" name="Taus" unit="°C"/>
<CHANNEL id="56" name="TA Gem." unit="°C"/>
<CHANNEL id="57" name="Programm HKM1" dop="0"/>
<CHANNEL id="58" name="Ext.HK Soll" unit="°C" dop="0"/>
<CHANNEL id="59" name="Ext.HK Soll_2" unit="°C" dop="0"/>
<CHANNEL id="60" name="TVL_A" unit="°C"/>
<CHANNEL id="61" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="62" name="TRA_A" unit="°C"/>
<CHANNEL id="63" name="TRs_A" unit="°C"/>
<CHANNEL id="64" name="HKZustand_A" dop="0"/>
<CHANNEL id="65" name="FRA Zustand" dop="0"/>
<CHANNEL id="66" name="TVL_1" unit="°C"/>
<CHANNEL id="67" name="TVLs_1" unit="°C" dop="0"/>
<CHANNEL id="68" name="TRA_1" unit="°C"/>
<CHANNEL id="69" name="TRs_1" unit="°C"/>
<CHANNEL id="70" name="HKZustand_1" dop="0"/>
<CHANNEL id="71" name="FR1 Zustand" dop="0"/>
<CHANNEL id="72" name="TVL_2" unit="°C"/>
<CHANNEL id="73" name="TVLs_2" unit="°C" dop="0"/>
<CHANNEL id="74" name="TRA_2" unit="°C"/>
<CHANNEL id="75" name="TRs_2" unit="°C"/>
<CHANNEL id="76" name="HKZustand_2" dop="0"/>
<CHANNEL id="77" name="FR2 Zustand" dop="0"/>
<CHANNEL id="78" name="TVL_3" unit="°C"/>
<CHANNEL id="79" name="TVLs_3" unit="°C" dop="0"/>
<CHANNEL id="80" name="TRA_3" unit="°C"/>
<CHANNEL id="81" name="TRs_3" unit="°C"/>
<CHANNEL id="82" name="HKZustand_3" dop="0"/>
<CHANNEL id="83" name="FR3 Zustand" dop="0"/>
<CHANNEL id="84" name="TVL_4" unit="°C"/>
<CHANNEL id="85" name="TVLs_4" unit="°C" dop="0"/>
<CHANNEL id="86" name="TRA_4" unit="°C"/>
<CHANNEL id="87" name="TRs_4" unit="°C"/>
<CHANNEL id="88" name="HKZustand_4" dop="0"/>
<CHANNEL id="89" name="FR4 Zustand" dop="0"/>
<CHANNEL id="90" name="TVL_B" unit="°C"/>
<CHANNEL id="91" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="92" name="TRA_B" unit="°C"/>
<CHANNEL id="93" name="TRs_B" unit="°C"/>
<CHANNEL id="94" name="HKZustand_B" dop="0"/>
<CHANNEL id="95" name="FRB Zustand" dop="0"/>
<CHANNEL id="96" name="TBA" unit="°C"/>
<CHANNEL id="97" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="98" name="TB1" unit="°C"/>
<CHANNEL id="99" name="TBs_1" unit="°C" dop="0"/>
<CHANNEL id="100" name="BoiZustand_1" dop="0"/>
<CHANNEL id="101" name="TB2" unit="°C"/>
<CHANNEL id="102" name="TBs_2" unit="°C" dop="0"/>
<CHANNEL id="103" name="BoiZustand_2" dop="0"/>
<CHANNEL id="104" name="TBB" unit="°C"/>
<CHANNEL id="105" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="106" name="HKR Anf" unit="°C"/>
<CHANNEL id="107" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="108" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="109" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="110" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="111" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="112" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="113" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="114" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="115" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="116" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="117" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="118" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="119" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="120" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="121" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="122" name="Anf. HKR15" unit="°C" dop="0"/>
<CHANNEL id="123" name="UsePos" dop="0"/>
<CHANNEL id="124" name="AUPSoll" unit="mm"/>
<CHANNEL id="125" name="AUPIst" unit="mm"/>
<CHANNEL id="126" name="AUPStrom" unit="mA"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Störung"/>
<CHANNEL id="0" bit="1" name="Stb"/>
<CHANNEL id="0" bit="2" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="RLP/PuffP"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="Es Rein Endl"/>
<CHANNEL id="1" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="Aschebox"/>
<CHANNEL id="4" bit="1" name="Netztrafo"/>
<CHANNEL id="4" bit="2" name="Netzrelais"/>
<CHANNEL id="4" bit="4" name="Lagerraum"/>
<CHANNEL id="4" bit="6" name="FLP"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="Spülung Aktiv"/>
<CHANNEL id="6" bit="0" name="EHK Anf"/>
<CHANNEL id="6" bit="2" name="EHK Anf2"/>
<CHANNEL id="6" bit="3" name="EHK Anf3"/>
<CHANNEL id="6" bit="4" name="EHKP"/>
<CHANNEL id="6" bit="6" name="EHKP2"/>
<CHANNEL id="6" bit="7" name="EHKP3"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="13" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="14" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK1 Run"/>
<CHANNEL id="6" bit="17" name="KASK2 Run"/>
<CHANNEL id="6" bit="18" name="KASK3 Run"/>
<CHANNEL id="6" bit="19" name="KASK4 Run"/>
<CHANNEL id="6" bit="20" name="KASK1 OK"/>
<CHANNEL id="6" bit="21" name="KASK2 OK"/>
<CHANNEL id="6" bit="22" name="KASK3 OK"/>
<CHANNEL id="6" bit="23" name="KASK4 OK"/>
<CHANNEL id="6" bit="24" name="Kask KWK Out"/>
<CHANNEL id="6" bit="25" name="Kask FW Out"/>
<CHANNEL id="6" bit="26" name="KASK KWK OK"/>
<CHANNEL id="6" bit="27" name="KASK FW OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Source: nano_pk.
    "nano_pk_v14_0_n": (
        "Nano-PK, V14.0n (112 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK" dop="0"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C" dop="0"/>
<CHANNEL id="5" name="TRL" unit="°C"/>
<CHANNEL id="6" name="TRLsoll" unit="°C" dop="0"/>
<CHANNEL id="7" name="Spreizung" unit="°C"/>
<CHANNEL id="8" name="TRG" unit="°C"/>
<CHANNEL id="9" name="SZist" unit="%" dop="0"/>
<CHANNEL id="10" name="SZsoll" unit="%"/>
<CHANNEL id="11" name="TPo" unit="°C"/>
<CHANNEL id="12" name="TPm" unit="°C"/>
<CHANNEL id="13" name="TPu" unit="°C"/>
<CHANNEL id="14" name="Puff Füllgrad" unit="%" dop="0"/>
<CHANNEL id="15" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="16" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="17" name="PuffZustand" dop="0"/>
<CHANNEL id="18" name="Höchste Anf" dop="0"/>
<CHANNEL id="19" name="TFW" unit="°C" dop="0"/>
<CHANNEL id="20" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="21" name="ESsoll" unit="%"/>
<CHANNEL id="22" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="23" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="24" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="25" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="26" name="ESRegler" unit="%" dop="0"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%" dop="0"/>
<CHANNEL id="29" name="Programm" dop="0"/>
<CHANNEL id="30" name="Störungs Nr" dop="0"/>
<CHANNEL id="31" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="32" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="33" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="34" name="I Sr" unit="mA" dop="0"/>
<CHANNEL id="35" name="I Rein" unit="mA" dop="0"/>
<CHANNEL id="36" name="LZ ES seit Füll." unit="Min" dop="0"/>
<CHANNEL id="37" name="LZ ES seit Ent." unit="Min" dop="0"/>
<CHANNEL id="38" name="Anzahl Entasch." dop="0"/>
<CHANNEL id="39" name="Anzahl SR Beweg." dop="0"/>
<CHANNEL id="40" name="Lagerstand" unit="kg" dop="0"/>
<CHANNEL id="41" name="Verbrauchszähler" unit="kg" dop="0"/>
<CHANNEL id="42" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="43" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="44" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="45" name="U_Lambda" unit="mV"/>
<CHANNEL id="46" name="U Netzteil" unit="mV" dop="0"/>
<CHANNEL id="47" name="T Spülung" unit="°C"/>
<CHANNEL id="48" name="BRT" unit="°C"/>
<CHANNEL id="49" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="50" name="TVG" unit="°C"/>
<CHANNEL id="51" name="TVG2" unit="°C"/>
<CHANNEL id="52" name="AIN17" unit="V"/>
<CHANNEL id="53" name="Taus" unit="°C"/>
<CHANNEL id="54" name="TA Gem." unit="°C"/>
<CHANNEL id="55" name="Ext.HK Soll" unit="°C" dop="0"/>
<CHANNEL id="56" name="TVL_A" unit="°C"/>
<CHANNEL id="57" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="58" name="TRA_A" unit="°C"/>
<CHANNEL id="59" name="TRs_A" unit="°C"/>
<CHANNEL id="60" name="HKZustand_A" dop="0"/>
<CHANNEL id="61" name="FRA Zustand" dop="0"/>
<CHANNEL id="62" name="TVL_1" unit="°C"/>
<CHANNEL id="63" name="TVLs_1" unit="°C" dop="0"/>
<CHANNEL id="64" name="TRA_1" unit="°C"/>
<CHANNEL id="65" name="TRs_1" unit="°C"/>
<CHANNEL id="66" name="HKZustand_1" dop="0"/>
<CHANNEL id="67" name="FR1 Zustand" dop="0"/>
<CHANNEL id="68" name="TVL_2" unit="°C"/>
<CHANNEL id="69" name="TVLs_2" unit="°C" dop="0"/>
<CHANNEL id="70" name="TRA_2" unit="°C"/>
<CHANNEL id="71" name="TRs_2" unit="°C"/>
<CHANNEL id="72" name="HKZustand_2" dop="0"/>
<CHANNEL id="73" name="FR2 Zustand" dop="0"/>
<CHANNEL id="74" name="TVL_B" unit="°C"/>
<CHANNEL id="75" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="76" name="TRA_B" unit="°C"/>
<CHANNEL id="77" name="TRs_B" unit="°C"/>
<CHANNEL id="78" name="HKZustand_B" dop="0"/>
<CHANNEL id="79" name="FRB Zustand" dop="0"/>
<CHANNEL id="80" name="TBA" unit="°C"/>
<CHANNEL id="81" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="82" name="TB1" unit="°C"/>
<CHANNEL id="83" name="TBs_1" unit="°C" dop="0"/>
<CHANNEL id="84" name="BoiZustand_1" dop="0"/>
<CHANNEL id="85" name="TBB" unit="°C"/>
<CHANNEL id="86" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="87" name="HKR Anf" unit="°C"/>
<CHANNEL id="88" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="89" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="90" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="91" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="92" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="93" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="94" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="95" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="96" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="97" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="98" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="99" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="100" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="101" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="102" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="103" name="Anf. HKR15" unit="°C" dop="0"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Störung"/>
<CHANNEL id="0" bit="1" name="Stb"/>
<CHANNEL id="0" bit="2" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="RLP/PuffP"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="Es Rein Endl"/>
<CHANNEL id="1" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="Aschebox"/>
<CHANNEL id="4" bit="1" name="Netztrafo"/>
<CHANNEL id="4" bit="2" name="Netzrelais"/>
<CHANNEL id="4" bit="4" name="Lagerraum"/>
<CHANNEL id="4" bit="6" name="FLP"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="Spülung Aktiv"/>
<CHANNEL id="6" bit="0" name="EHK Anf"/>
<CHANNEL id="6" bit="2" name="EHK Anf2"/>
<CHANNEL id="6" bit="3" name="EHK Anf3"/>
<CHANNEL id="6" bit="4" name="EHKP"/>
<CHANNEL id="6" bit="6" name="EHKP2"/>
<CHANNEL id="6" bit="7" name="EHKP3"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="13" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="14" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK1 Run"/>
<CHANNEL id="6" bit="17" name="KASK2 Run"/>
<CHANNEL id="6" bit="18" name="KASK3 Run"/>
<CHANNEL id="6" bit="19" name="KASK4 Run"/>
<CHANNEL id="6" bit="20" name="KASK1 OK"/>
<CHANNEL id="6" bit="21" name="KASK2 OK"/>
<CHANNEL id="6" bit="22" name="KASK3 OK"/>
<CHANNEL id="6" bit="23" name="KASK4 OK"/>
<CHANNEL id="6" bit="24" name="Kask KWK Out"/>
<CHANNEL id="6" bit="25" name="Kask FW Out"/>
<CHANNEL id="6" bit="26" name="KASK KWK OK"/>
<CHANNEL id="6" bit="27" name="KASK FW OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Source: nano_pk.
    "nano_pk_v14_0_m": (
        "Nano-PK / Classic Lambda, V14.0m (154 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRG" unit="°C"/>
<CHANNEL id="6" name="SZist" unit="%"/>
<CHANNEL id="7" name="SZsoll" unit="%"/>
<CHANNEL id="8" name="Leistung" unit="%"/>
<CHANNEL id="9" name="ESsoll" unit="%"/>
<CHANNEL id="10" name="I Es" unit="mA"/>
<CHANNEL id="11" name="I Ra" unit="mA"/>
<CHANNEL id="12" name="I Aa" unit="mA"/>
<CHANNEL id="13" name="I Sr" unit="mA"/>
<CHANNEL id="14" name="I Rein" unit="mA"/>
<CHANNEL id="15" name="Taus" unit="°C"/>
<CHANNEL id="16" name="TA Gem." unit="°C"/>
<CHANNEL id="17" name="TPo" unit="°C"/>
<CHANNEL id="18" name="TPmo" unit="°C"/>
<CHANNEL id="19" name="TPm" unit="°C"/>
<CHANNEL id="20" name="TPmu" unit="°C"/>
<CHANNEL id="21" name="TPu" unit="°C"/>
<CHANNEL id="22" name="TFW" unit="°C"/>
<CHANNEL id="23" name="TRL" unit="°C"/>
<CHANNEL id="24" name="TRLsoll" unit="°C"/>
<CHANNEL id="25" name="Tplat" unit="°C"/>
<CHANNEL id="26" name="BRT" unit="°C"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%"/>
<CHANNEL id="29" name="ESRegler" unit="%"/>
<CHANNEL id="30" name="BLDC_ES ist" unit="rpm"/>
<CHANNEL id="31" name="BLDC_ES soll" unit="rpm"/>
<CHANNEL id="32" name="LZ ES seit Füll." unit="Min"/>
<CHANNEL id="33" name="LZ ES seit Ent." unit="Min"/>
<CHANNEL id="34" name="Anzahl Entasch."/>
<CHANNEL id="35" name="Anzahl SR Beweg."/>
<CHANNEL id="36" name="Heiz P Lambda" unit="W"/>
<CHANNEL id="37" name="Heiz U Lambda" unit="V"/>
<CHANNEL id="38" name="Heiz I Lambda" unit="mA"/>
<CHANNEL id="39" name="Sens U Lambda" unit="mV"/>
<CHANNEL id="40" name="PuffZustand"/>
<CHANNEL id="41" name="Puffer_soll" unit="°C"/>
<CHANNEL id="42" name="Puff Füllgrad" unit="%"/>
<CHANNEL id="43" name="max.Leist.P3F.HT" unit="%"/>
<CHANNEL id="44" name="Spreizung" unit="°C"/>
<CHANNEL id="45" name="AIN17" unit="V"/>
<CHANNEL id="46" name="Lagerstand" unit="kg"/>
<CHANNEL id="47" name="Verbrauchszähler" unit="kg"/>
<CHANNEL id="48" name="UsePos"/>
<CHANNEL id="49" name="Störungs Nr"/>
<CHANNEL id="50" name="TVL_A" unit="°C"/>
<CHANNEL id="51" name="TVLs_A" unit="°C"/>
<CHANNEL id="52" name="TRA_A" unit="°C"/>
<CHANNEL id="53" name="TRs_A" unit="°C"/>
<CHANNEL id="54" name="HKZustand_A"/>
<CHANNEL id="55" name="FRA Zustand"/>
<CHANNEL id="56" name="TVL_1" unit="°C"/>
<CHANNEL id="57" name="TVLs_1" unit="°C"/>
<CHANNEL id="58" name="TRA_1" unit="°C"/>
<CHANNEL id="59" name="TRs_1" unit="°C"/>
<CHANNEL id="60" name="HKZustand_1"/>
<CHANNEL id="61" name="FR1 Zustand"/>
<CHANNEL id="62" name="TVL_2" unit="°C"/>
<CHANNEL id="63" name="TVLs_2" unit="°C"/>
<CHANNEL id="64" name="TRA_2" unit="°C"/>
<CHANNEL id="65" name="TRs_2" unit="°C"/>
<CHANNEL id="66" name="HKZustand_2"/>
<CHANNEL id="67" name="FR2 Zustand"/>
<CHANNEL id="68" name="TVL_3" unit="°C"/>
<CHANNEL id="69" name="TVLs_3" unit="°C"/>
<CHANNEL id="70" name="TRA_3" unit="°C"/>
<CHANNEL id="71" name="TRs_3" unit="°C"/>
<CHANNEL id="72" name="HKZustand_3"/>
<CHANNEL id="73" name="FR3 Zustand"/>
<CHANNEL id="74" name="TVL_4" unit="°C"/>
<CHANNEL id="75" name="TVLs_4" unit="°C"/>
<CHANNEL id="76" name="TRA_4" unit="°C"/>
<CHANNEL id="77" name="TRs_4" unit="°C"/>
<CHANNEL id="78" name="HKZustand_4"/>
<CHANNEL id="79" name="FR4 Zustand"/>
<CHANNEL id="80" name="TVL_5" unit="°C"/>
<CHANNEL id="81" name="TVLs_5" unit="°C"/>
<CHANNEL id="82" name="TRA_5" unit="°C"/>
<CHANNEL id="83" name="TRs_5" unit="°C"/>
<CHANNEL id="84" name="HKZustand_5"/>
<CHANNEL id="85" name="FR5 Zustand"/>
<CHANNEL id="86" name="TVL_6" unit="°C"/>
<CHANNEL id="87" name="TVLs_6" unit="°C"/>
<CHANNEL id="88" name="TRA_6" unit="°C"/>
<CHANNEL id="89" name="TRs_6" unit="°C"/>
<CHANNEL id="90" name="HKZustand_6"/>
<CHANNEL id="91" name="FR6 Zustand"/>
<CHANNEL id="92" name="TBA" unit="°C"/>
<CHANNEL id="93" name="TBs_A" unit="°C"/>
<CHANNEL id="94" name="DUMMY"/>
<CHANNEL id="95" name="TB1" unit="°C"/>
<CHANNEL id="96" name="TBs_1" unit="°C"/>
<CHANNEL id="97" name="DUMMY"/>
<CHANNEL id="98" name="TB2" unit="°C"/>
<CHANNEL id="99" name="TBs_2" unit="°C"/>
<CHANNEL id="100" name="DUMMY"/>
<CHANNEL id="101" name="TB3" unit="°C"/>
<CHANNEL id="102" name="TBs_3" unit="°C"/>
<CHANNEL id="103" name="DUMMY"/>
<CHANNEL id="104" name="Ext.HK Soll"/>
<CHANNEL id="105" name="Ext.HK Soll_2"/>
<CHANNEL id="106" name="Ext.HK Soll_3"/>
<CHANNEL id="107" name="Höchste Anf"/>
<CHANNEL id="108" name="Anf. HKR0" unit="°C"/>
<CHANNEL id="109" name="Anf. HKR1" unit="°C"/>
<CHANNEL id="110" name="Anf. HKR2" unit="°C"/>
<CHANNEL id="111" name="Anf. HKR3" unit="°C"/>
<CHANNEL id="112" name="Anf. HKR4" unit="°C"/>
<CHANNEL id="113" name="Anf. HKR5" unit="°C"/>
<CHANNEL id="114" name="Anf. HKR6" unit="°C"/>
<CHANNEL id="115" name="Anf. HKR7" unit="°C"/>
<CHANNEL id="116" name="Anf. HKR8" unit="°C"/>
<CHANNEL id="117" name="Anf. HKR9" unit="°C"/>
<CHANNEL id="118" name="Anf. HKR10" unit="°C"/>
<CHANNEL id="119" name="Anf. HKR11" unit="°C"/>
<CHANNEL id="120" name="Anf. HKR12" unit="°C"/>
<CHANNEL id="121" name="Anf. HKR13" unit="°C"/>
<CHANNEL id="122" name="Anf. HKR14" unit="°C"/>
<CHANNEL id="123" name="Anf. HKR15" unit="°C"/>
<CHANNEL id="124" name="T Spülung" unit="°C"/>
<CHANNEL id="125" name="Programm HKM1"/>
<CHANNEL id="126" name="Programm HKM2"/>
<CHANNEL id="127" name="TVG" unit="°C"/>
<CHANNEL id="128" name="DUMMY"/>
<CHANNEL id="129" name="DUMMY"/>
<CHANNEL id="130" name="U Netzteil" unit="mV"/>
<CHANNEL id="131" name="TBB" unit="°C"/>
<CHANNEL id="132" name="TBs_B" unit="°C"/>
<CHANNEL id="133" name="DUMMY"/>
<CHANNEL id="134" name="TVL_B" unit="°C"/>
<CHANNEL id="135" name="TVLs_B" unit="°C"/>
<CHANNEL id="136" name="TRB" unit="°C"/>
<CHANNEL id="137" name="TRs_B" unit="°C"/>
<CHANNEL id="138" name="HKZustand_B"/>
<CHANNEL id="139" name="TRA_B" unit="°C"/>
<CHANNEL id="140" name="FRB Zustand"/>
<CHANNEL id="141" name="Programm"/>
<CHANNEL id="142" name="Anf. EHK Spg" unit="V"/>
<CHANNEL id="143" name="Puffer_soll oben" unit="°C"/>
<CHANNEL id="144" name="Puffer_soll unten" unit="°C"/>
<CHANNEL id="145" name="BoiZustand_1"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Stb"/>
<CHANNEL id="0" bit="1" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="Es Rein Endl"/>
<CHANNEL id="0" bit="4" name="HKPA"/>
<CHANNEL id="0" bit="5" name="MAA"/>
<CHANNEL id="0" bit="6" name="MAZ"/>
<CHANNEL id="0" bit="7" name="HKP1"/>
<CHANNEL id="0" bit="8" name="M1A"/>
<CHANNEL id="0" bit="9" name="M1Z"/>
<CHANNEL id="0" bit="10" name="HKP2"/>
<CHANNEL id="0" bit="11" name="M2A"/>
<CHANNEL id="0" bit="12" name="M2Z"/>
<CHANNEL id="0" bit="13" name="Störung"/>
<CHANNEL id="0" bit="14" name="WS freig."/>
<CHANNEL id="0" bit="15" name="Akt. Code"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="RLm_auf"/>
<CHANNEL id="1" bit="13" name="RLm_zu"/>
<CHANNEL id="1" bit="14" name="RLP/PuffP"/>
<CHANNEL id="2" bit="0" name="BPA"/>
<CHANNEL id="2" bit="1" name="BP1"/>
<CHANNEL id="2" bit="2" name="BP2"/>
<CHANNEL id="2" bit="3" name="BP3"/>
<CHANNEL id="2" bit="4" name="BZPA"/>
<CHANNEL id="2" bit="5" name="BZP1"/>
<CHANNEL id="2" bit="6" name="BZP2"/>
<CHANNEL id="2" bit="7" name="BZP3"/>
<CHANNEL id="2" bit="8" name="EHKP"/>
<CHANNEL id="2" bit="9" name="EHKP2"/>
<CHANNEL id="2" bit="10" name="EHKP3"/>
<CHANNEL id="2" bit="11" name="EHK Anf"/>
<CHANNEL id="2" bit="12" name="EHK Anf2"/>
<CHANNEL id="2" bit="13" name="EHK Anf3"/>
<CHANNEL id="3" bit="0" name="HKP3"/>
<CHANNEL id="3" bit="1" name="M3A"/>
<CHANNEL id="3" bit="2" name="M3Z"/>
<CHANNEL id="3" bit="3" name="HKP4"/>
<CHANNEL id="3" bit="4" name="M4A"/>
<CHANNEL id="3" bit="5" name="M4Z"/>
<CHANNEL id="3" bit="6" name="HKP5"/>
<CHANNEL id="3" bit="7" name="M5A"/>
<CHANNEL id="3" bit="8" name="M5Z"/>
<CHANNEL id="3" bit="9" name="HKP6"/>
<CHANNEL id="3" bit="10" name="M6A"/>
<CHANNEL id="3" bit="11" name="M6Z"/>
<CHANNEL id="3" bit="14" name="Entasch gesp."/>
<CHANNEL id="3" bit="15" name="ATW"/>
<CHANNEL id="4" bit="0" name="HKPB"/>
<CHANNEL id="4" bit="1" name="MBA"/>
<CHANNEL id="4" bit="2" name="MBZ"/>
<CHANNEL id="4" bit="3" name="BPB"/>
<CHANNEL id="4" bit="4" name="BZPB"/>
<CHANNEL id="4" bit="5" name="KASK KWK OK"/>
<CHANNEL id="4" bit="6" name="KASK FW OK"/>
<CHANNEL id="4" bit="8" name="KASK1 Run"/>
<CHANNEL id="4" bit="9" name="KASK2 Run"/>
<CHANNEL id="4" bit="10" name="KASK3 Run"/>
<CHANNEL id="4" bit="11" name="KASK4 Run"/>
<CHANNEL id="4" bit="12" name="FW Freig."/>
<CHANNEL id="4" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="4" bit="14" name="HKV"/>
<CHANNEL id="4" bit="15" name="FLP"/>
<CHANNEL id="5" bit="5" name="Netztrafo"/>
<CHANNEL id="5" bit="6" name="Netzrelais"/>
<CHANNEL id="5" bit="7" name="Lagerraum"/>
<CHANNEL id="5" bit="8" name="Aschebox"/>
<CHANNEL id="5" bit="16" name="KASK1 OK"/>
<CHANNEL id="5" bit="17" name="KASK2 OK"/>
<CHANNEL id="5" bit="18" name="KASK3 OK"/>
<CHANNEL id="5" bit="19" name="KASK4 OK"/>
<CHANNEL id="6" bit="0" name="gFlP"/>
<CHANNEL id="6" bit="1" name="gFlM auf"/>
<CHANNEL id="6" bit="2" name="gFlM zu"/>
<CHANNEL id="6" bit="4" name="Spülung Aktiv"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="4" name="Kask FW Out"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 P3"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="8" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="Kask KWK Out"/>
<CHANNEL id="7" bit="20" name="DReg3 P2"/>
<CHANNEL id="7" bit="21" name="DReg3 P3"/>
<CHANNEL id="7" bit="22" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="23" name="DReg3 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Source: nano_pk.
    "nano_pk_v14_0_l": (
        "Nano-PK, V14.0l (149 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRG" unit="°C"/>
<CHANNEL id="6" name="SZist" unit="%"/>
<CHANNEL id="7" name="SZsoll" unit="%"/>
<CHANNEL id="8" name="Leistung" unit="%"/>
<CHANNEL id="9" name="ESsoll" unit="%"/>
<CHANNEL id="10" name="I Es" unit="mA"/>
<CHANNEL id="11" name="I Ra" unit="mA"/>
<CHANNEL id="12" name="I Aa" unit="mA"/>
<CHANNEL id="13" name="I Sr" unit="mA"/>
<CHANNEL id="14" name="I Rein" unit="mA"/>
<CHANNEL id="15" name="Taus" unit="°C"/>
<CHANNEL id="16" name="TA Gem." unit="°C"/>
<CHANNEL id="17" name="TPo" unit="°C"/>
<CHANNEL id="18" name="TPmo" unit="°C"/>
<CHANNEL id="19" name="TPm" unit="°C"/>
<CHANNEL id="20" name="TPmu" unit="°C"/>
<CHANNEL id="21" name="TPu" unit="°C"/>
<CHANNEL id="22" name="TFW" unit="°C"/>
<CHANNEL id="23" name="TRL" unit="°C"/>
<CHANNEL id="24" name="TRLsoll" unit="°C"/>
<CHANNEL id="25" name="Tplat" unit="°C"/>
<CHANNEL id="26" name="BRT" unit="°C"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%"/>
<CHANNEL id="29" name="ESRegler" unit="%"/>
<CHANNEL id="30" name="BLDC_ES ist" unit="rpm"/>
<CHANNEL id="31" name="BLDC_ES soll" unit="rpm"/>
<CHANNEL id="32" name="LZ ES seit Füll." unit="Min"/>
<CHANNEL id="33" name="LZ ES seit Ent." unit="Min"/>
<CHANNEL id="34" name="Anzahl Entasch."/>
<CHANNEL id="35" name="Anzahl SR Beweg."/>
<CHANNEL id="36" name="Heiz P Lambda" unit="W"/>
<CHANNEL id="37" name="Heiz U Lambda" unit="V"/>
<CHANNEL id="38" name="Heiz I Lambda" unit="mA"/>
<CHANNEL id="39" name="Sens U Lambda" unit="mV"/>
<CHANNEL id="40" name="PuffZustand"/>
<CHANNEL id="41" name="Puffer_soll" unit="°C"/>
<CHANNEL id="42" name="Puff Füllgrad" unit="%"/>
<CHANNEL id="43" name="max.Leist.P3F.HT" unit="%"/>
<CHANNEL id="44" name="Spreizung" unit="°C"/>
<CHANNEL id="45" name="AIN17" unit="V"/>
<CHANNEL id="46" name="Lagerstand" unit="kg"/>
<CHANNEL id="47" name="Verbrauchszähler" unit="kg"/>
<CHANNEL id="48" name="UsePos"/>
<CHANNEL id="49" name="Störungs Nr"/>
<CHANNEL id="50" name="TVL_A" unit="°C"/>
<CHANNEL id="51" name="TVLs_A" unit="°C"/>
<CHANNEL id="52" name="TRA_A" unit="°C"/>
<CHANNEL id="53" name="TRs_A" unit="°C"/>
<CHANNEL id="54" name="HKZustand_A"/>
<CHANNEL id="55" name="FRA Zustand"/>
<CHANNEL id="56" name="TVL_1" unit="°C"/>
<CHANNEL id="57" name="TVLs_1" unit="°C"/>
<CHANNEL id="58" name="TRA_1" unit="°C"/>
<CHANNEL id="59" name="TRs_1" unit="°C"/>
<CHANNEL id="60" name="HKZustand_1"/>
<CHANNEL id="61" name="FR1 Zustand"/>
<CHANNEL id="62" name="TVL_2" unit="°C"/>
<CHANNEL id="63" name="TVLs_2" unit="°C"/>
<CHANNEL id="64" name="TRA_2" unit="°C"/>
<CHANNEL id="65" name="TRs_2" unit="°C"/>
<CHANNEL id="66" name="HKZustand_2"/>
<CHANNEL id="67" name="FR2 Zustand"/>
<CHANNEL id="68" name="TVL_3" unit="°C"/>
<CHANNEL id="69" name="TVLs_3" unit="°C"/>
<CHANNEL id="70" name="TRA_3" unit="°C"/>
<CHANNEL id="71" name="TRs_3" unit="°C"/>
<CHANNEL id="72" name="HKZustand_3"/>
<CHANNEL id="73" name="FR3 Zustand"/>
<CHANNEL id="74" name="TVL_4" unit="°C"/>
<CHANNEL id="75" name="TVLs_4" unit="°C"/>
<CHANNEL id="76" name="TRA_4" unit="°C"/>
<CHANNEL id="77" name="TRs_4" unit="°C"/>
<CHANNEL id="78" name="HKZustand_4"/>
<CHANNEL id="79" name="FR4 Zustand"/>
<CHANNEL id="80" name="TVL_5" unit="°C"/>
<CHANNEL id="81" name="TVLs_5" unit="°C"/>
<CHANNEL id="82" name="TRA_5" unit="°C"/>
<CHANNEL id="83" name="TRs_5" unit="°C"/>
<CHANNEL id="84" name="HKZustand_5"/>
<CHANNEL id="85" name="FR5 Zustand"/>
<CHANNEL id="86" name="TVL_6" unit="°C"/>
<CHANNEL id="87" name="TVLs_6" unit="°C"/>
<CHANNEL id="88" name="TRA_6" unit="°C"/>
<CHANNEL id="89" name="TRs_6" unit="°C"/>
<CHANNEL id="90" name="HKZustand_6"/>
<CHANNEL id="91" name="FR6 Zustand"/>
<CHANNEL id="92" name="TBA" unit="°C"/>
<CHANNEL id="93" name="TBs_A" unit="°C"/>
<CHANNEL id="94" name="BoiZustand_A"/>
<CHANNEL id="95" name="TB1" unit="°C"/>
<CHANNEL id="96" name="TBs_1" unit="°C"/>
<CHANNEL id="97" name="BoiZustand_1"/>
<CHANNEL id="98" name="TB2" unit="°C"/>
<CHANNEL id="99" name="TBs_2" unit="°C"/>
<CHANNEL id="100" name="BoiZustand_2"/>
<CHANNEL id="101" name="TB3" unit="°C"/>
<CHANNEL id="102" name="TBs_3" unit="°C"/>
<CHANNEL id="103" name="BoiZustand_3"/>
<CHANNEL id="104" name="Ext.HK Soll"/>
<CHANNEL id="105" name="Ext.HK Soll_2"/>
<CHANNEL id="106" name="Ext.HK Soll_3"/>
<CHANNEL id="107" name="Höchste Anf"/>
<CHANNEL id="108" name="Anf. HKR0" unit="°C"/>
<CHANNEL id="109" name="Anf. HKR1" unit="°C"/>
<CHANNEL id="110" name="Anf. HKR2" unit="°C"/>
<CHANNEL id="111" name="Anf. HKR3" unit="°C"/>
<CHANNEL id="112" name="Anf. HKR4" unit="°C"/>
<CHANNEL id="113" name="Anf. HKR5" unit="°C"/>
<CHANNEL id="114" name="Anf. HKR6" unit="°C"/>
<CHANNEL id="115" name="Anf. HKR7" unit="°C"/>
<CHANNEL id="116" name="Anf. HKR8" unit="°C"/>
<CHANNEL id="117" name="Anf. HKR9" unit="°C"/>
<CHANNEL id="118" name="Anf. HKR10" unit="°C"/>
<CHANNEL id="119" name="Anf. HKR11" unit="°C"/>
<CHANNEL id="120" name="Anf. HKR12" unit="°C"/>
<CHANNEL id="121" name="Anf. HKR13" unit="°C"/>
<CHANNEL id="122" name="Anf. HKR14" unit="°C"/>
<CHANNEL id="123" name="Anf. HKR15" unit="°C"/>
<CHANNEL id="124" name="T Spülung" unit="°C"/>
<CHANNEL id="125" name="DiffReg S1" unit="°C"/>
<CHANNEL id="126" name="DiffReg S2" unit="°C"/>
<CHANNEL id="127" name="TVG" unit="°C"/>
<CHANNEL id="128" name="DiffReg2 S3" unit="°C"/>
<CHANNEL id="129" name="DiffReg2 S4" unit="°C"/>
<CHANNEL id="130" name="U Netzteil" unit="mV"/>
<CHANNEL id="131" name="TBB" unit="°C"/>
<CHANNEL id="132" name="TBs_B" unit="°C"/>
<CHANNEL id="133" name="BoiZustand_B"/>
<CHANNEL id="134" name="TVL_B" unit="°C"/>
<CHANNEL id="135" name="TVLs_B" unit="°C"/>
<CHANNEL id="136" name="TRB" unit="°C"/>
<CHANNEL id="137" name="TRs_B" unit="°C"/>
<CHANNEL id="138" name="HKZustand_B"/>
<CHANNEL id="139" name="TRA_B" unit="°C"/>
<CHANNEL id="140" name="FRB Zustand"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Stb"/>
<CHANNEL id="0" bit="1" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="Es Rein Endl"/>
<CHANNEL id="0" bit="4" name="HKPA"/>
<CHANNEL id="0" bit="5" name="MAA"/>
<CHANNEL id="0" bit="6" name="MAZ"/>
<CHANNEL id="0" bit="7" name="HKP1"/>
<CHANNEL id="0" bit="8" name="M1A"/>
<CHANNEL id="0" bit="9" name="M1Z"/>
<CHANNEL id="0" bit="10" name="HKP2"/>
<CHANNEL id="0" bit="11" name="M2A"/>
<CHANNEL id="0" bit="12" name="M2Z"/>
<CHANNEL id="0" bit="13" name="Störung"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="RLm_auf"/>
<CHANNEL id="1" bit="13" name="RLm_zu"/>
<CHANNEL id="1" bit="14" name="RL Pumpe"/>
<CHANNEL id="2" bit="0" name="BPA"/>
<CHANNEL id="2" bit="1" name="BP1"/>
<CHANNEL id="2" bit="2" name="BP2"/>
<CHANNEL id="2" bit="3" name="BP3"/>
<CHANNEL id="2" bit="4" name="BZPA"/>
<CHANNEL id="2" bit="5" name="BZP1"/>
<CHANNEL id="2" bit="6" name="BZP2"/>
<CHANNEL id="2" bit="7" name="BZP3"/>
<CHANNEL id="2" bit="8" name="EHKP"/>
<CHANNEL id="2" bit="9" name="EHKP2"/>
<CHANNEL id="2" bit="10" name="EHKP3"/>
<CHANNEL id="2" bit="11" name="EHK Anf"/>
<CHANNEL id="2" bit="12" name="EHK Anf2"/>
<CHANNEL id="2" bit="13" name="EHK Anf3"/>
<CHANNEL id="3" bit="0" name="HKP3"/>
<CHANNEL id="3" bit="1" name="M3A"/>
<CHANNEL id="3" bit="2" name="M3Z"/>
<CHANNEL id="3" bit="3" name="HKP4"/>
<CHANNEL id="3" bit="4" name="M4A"/>
<CHANNEL id="3" bit="5" name="M4Z"/>
<CHANNEL id="3" bit="6" name="HKP5"/>
<CHANNEL id="3" bit="7" name="M5A"/>
<CHANNEL id="3" bit="8" name="M5Z"/>
<CHANNEL id="3" bit="9" name="HKP6"/>
<CHANNEL id="3" bit="10" name="M6A"/>
<CHANNEL id="3" bit="11" name="M6Z"/>
<CHANNEL id="3" bit="13" name="PuffP"/>
<CHANNEL id="3" bit="14" name="Entasch gesp."/>
<CHANNEL id="3" bit="15" name="ATW"/>
<CHANNEL id="4" bit="0" name="HKPB"/>
<CHANNEL id="4" bit="1" name="MBA"/>
<CHANNEL id="4" bit="2" name="MBZ"/>
<CHANNEL id="4" bit="3" name="BPB"/>
<CHANNEL id="4" bit="4" name="BZPB"/>
<CHANNEL id="4" bit="8" name="KASK1 Run"/>
<CHANNEL id="4" bit="9" name="KASK2 Run"/>
<CHANNEL id="4" bit="10" name="KASK3 Run"/>
<CHANNEL id="4" bit="11" name="KASK4 Run"/>
<CHANNEL id="4" bit="12" name="FW Freig."/>
<CHANNEL id="4" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="4" bit="14" name="HKV"/>
<CHANNEL id="4" bit="15" name="FLP"/>
<CHANNEL id="5" bit="5" name="Netztrafo"/>
<CHANNEL id="5" bit="6" name="Netzrelais"/>
<CHANNEL id="5" bit="7" name="Lagerraum"/>
<CHANNEL id="5" bit="8" name="Aschebox"/>
<CHANNEL id="6" bit="0" name="gFlP"/>
<CHANNEL id="6" bit="1" name="gFlM auf"/>
<CHANNEL id="6" bit="2" name="gFlM zu"/>
<CHANNEL id="6" bit="4" name="Spülung Aktiv"/>
<CHANNEL id="7" bit="0" name="DReg P1"/>
<CHANNEL id="7" bit="1" name="DReg P2"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="4" name="Oel Out"/>
<CHANNEL id="7" bit="5" name="DReg2 P1"/>
<CHANNEL id="7" bit="6" name="DReg2 P2"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="8" name="DReg2 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Source: nano_pk.
    "nano_pk_v14_0_k": (
        "Nano-PK, V14.0k (190 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRG" unit="°C"/>
<CHANNEL id="6" name="SZist" unit="%"/>
<CHANNEL id="7" name="SZsoll" unit="%"/>
<CHANNEL id="8" name="Leistung" unit="%"/>
<CHANNEL id="9" name="ESsoll" unit="%"/>
<CHANNEL id="10" name="I Es" unit="mA"/>
<CHANNEL id="11" name="I Ra" unit="mA"/>
<CHANNEL id="12" name="I Aa" unit="mA"/>
<CHANNEL id="13" name="I Sr" unit="mA"/>
<CHANNEL id="14" name="I Rein" unit="mA"/>
<CHANNEL id="15" name="Taus" unit="°C"/>
<CHANNEL id="16" name="TA Gem." unit="°C"/>
<CHANNEL id="17" name="TPo" unit="°C"/>
<CHANNEL id="18" name="TPmo" unit="°C"/>
<CHANNEL id="19" name="TPm" unit="°C"/>
<CHANNEL id="20" name="TPmu" unit="°C"/>
<CHANNEL id="21" name="TPu" unit="°C"/>
<CHANNEL id="22" name="TFW" unit="°C"/>
<CHANNEL id="23" name="TRL" unit="°C"/>
<CHANNEL id="24" name="TRLsoll" unit="°C"/>
<CHANNEL id="25" name="Tplat" unit="°C"/>
<CHANNEL id="26" name="BRT" unit="°C"/>
<CHANNEL id="27" name="Regler K"/>
<CHANNEL id="28" name="KeBrstScale" unit="%"/>
<CHANNEL id="29" name="ESRegler" unit="%"/>
<CHANNEL id="30" name="BLDC_ES ist" unit="rpm"/>
<CHANNEL id="31" name="BLDC_ES soll" unit="rpm"/>
<CHANNEL id="32" name="LZ ES seit Füll." unit="Min"/>
<CHANNEL id="33" name="LZ ES seit Ent." unit="Min"/>
<CHANNEL id="34" name="Anzahl Entasch."/>
<CHANNEL id="35" name="Anzahl SR Beweg."/>
<CHANNEL id="36" name="Heiz P Lambda" unit="W"/>
<CHANNEL id="37" name="Heiz U Lambda" unit="V"/>
<CHANNEL id="38" name="Heiz I Lambda" unit="mA"/>
<CHANNEL id="39" name="Sens U Lambda" unit="mV"/>
<CHANNEL id="40" name="PuffZustand"/>
<CHANNEL id="41" name="Puffer_soll" unit="°C"/>
<CHANNEL id="42" name="Puff Füllgrad" unit="%"/>
<CHANNEL id="43" name="max.Leist.P3F.HT" unit="%"/>
<CHANNEL id="44" name="Spreizung" unit="°C"/>
<CHANNEL id="45" name="AIN17" unit="V"/>
<CHANNEL id="46" name="Lagerstand" unit="kg"/>
<CHANNEL id="47" name="Verbrauchszähler" unit="kg"/>
<CHANNEL id="48" name="UsePos"/>
<CHANNEL id="49" name="Störungs Nr"/>
<CHANNEL id="50" name="TVL_A" unit="°C"/>
<CHANNEL id="51" name="TVLs_A" unit="°C"/>
<CHANNEL id="52" name="TRA_A" unit="°C"/>
<CHANNEL id="53" name="TRs_A" unit="°C"/>
<CHANNEL id="54" name="HKZustand_A"/>
<CHANNEL id="55" name="FRA Zustand"/>
<CHANNEL id="56" name="TVL_1" unit="°C"/>
<CHANNEL id="57" name="TVLs_1" unit="°C"/>
<CHANNEL id="58" name="TRA_1" unit="°C"/>
<CHANNEL id="59" name="TRs_1" unit="°C"/>
<CHANNEL id="60" name="HKZustand_1"/>
<CHANNEL id="61" name="FR1 Zustand"/>
<CHANNEL id="62" name="TVL_2" unit="°C"/>
<CHANNEL id="63" name="TVLs_2" unit="°C"/>
<CHANNEL id="64" name="TRA_2" unit="°C"/>
<CHANNEL id="65" name="TRs_2" unit="°C"/>
<CHANNEL id="66" name="HKZustand_2"/>
<CHANNEL id="67" name="FR2 Zustand"/>
<CHANNEL id="68" name="TVL_3" unit="°C"/>
<CHANNEL id="69" name="TVLs_3" unit="°C"/>
<CHANNEL id="70" name="TRA_3" unit="°C"/>
<CHANNEL id="71" name="TRs_3" unit="°C"/>
<CHANNEL id="72" name="HKZustand_3"/>
<CHANNEL id="73" name="FR3 Zustand"/>
<CHANNEL id="74" name="TVL_4" unit="°C"/>
<CHANNEL id="75" name="TVLs_4" unit="°C"/>
<CHANNEL id="76" name="TRA_4" unit="°C"/>
<CHANNEL id="77" name="TRs_4" unit="°C"/>
<CHANNEL id="78" name="HKZustand_4"/>
<CHANNEL id="79" name="FR4 Zustand"/>
<CHANNEL id="80" name="TVL_5" unit="°C"/>
<CHANNEL id="81" name="TVLs_5" unit="°C"/>
<CHANNEL id="82" name="TRA_5" unit="°C"/>
<CHANNEL id="83" name="TRs_5" unit="°C"/>
<CHANNEL id="84" name="HKZustand_5"/>
<CHANNEL id="85" name="FR5 Zustand"/>
<CHANNEL id="86" name="TVL_6" unit="°C"/>
<CHANNEL id="87" name="TVLs_6" unit="°C"/>
<CHANNEL id="88" name="TRA_6" unit="°C"/>
<CHANNEL id="89" name="TRs_6" unit="°C"/>
<CHANNEL id="90" name="HKZustand_6"/>
<CHANNEL id="91" name="FR6 Zustand"/>
<CHANNEL id="92" name="TBA" unit="°C"/>
<CHANNEL id="93" name="TBs_A" unit="°C"/>
<CHANNEL id="94" name="BoiZustand_A"/>
<CHANNEL id="95" name="TB1" unit="°C"/>
<CHANNEL id="96" name="TBs_1" unit="°C"/>
<CHANNEL id="97" name="BoiZustand_1"/>
<CHANNEL id="98" name="TB2" unit="°C"/>
<CHANNEL id="99" name="TBs_2" unit="°C"/>
<CHANNEL id="100" name="BoiZustand_2"/>
<CHANNEL id="101" name="TB3" unit="°C"/>
<CHANNEL id="102" name="TBs_3" unit="°C"/>
<CHANNEL id="103" name="BoiZustand_3"/>
<CHANNEL id="104" name="Ext.HK Soll"/>
<CHANNEL id="105" name="Ext.HK Soll_2"/>
<CHANNEL id="106" name="Ext.HK Soll_3"/>
<CHANNEL id="107" name="Höchste Anf"/>
<CHANNEL id="108" name="Anf. HKR0" unit="°C"/>
<CHANNEL id="109" name="Anf. HKR1" unit="°C"/>
<CHANNEL id="110" name="Anf. HKR2" unit="°C"/>
<CHANNEL id="111" name="Anf. HKR3" unit="°C"/>
<CHANNEL id="112" name="Anf. HKR4" unit="°C"/>
<CHANNEL id="113" name="Anf. HKR5" unit="°C"/>
<CHANNEL id="114" name="Anf. HKR6" unit="°C"/>
<CHANNEL id="115" name="Anf. HKR7" unit="°C"/>
<CHANNEL id="116" name="Anf. HKR8" unit="°C"/>
<CHANNEL id="117" name="Anf. HKR9" unit="°C"/>
<CHANNEL id="118" name="Anf. HKR10" unit="°C"/>
<CHANNEL id="119" name="Anf. HKR11" unit="°C"/>
<CHANNEL id="120" name="Anf. HKR12" unit="°C"/>
<CHANNEL id="121" name="Anf. HKR13" unit="°C"/>
<CHANNEL id="122" name="Anf. HKR14" unit="°C"/>
<CHANNEL id="123" name="Anf. HKR15" unit="°C"/>
<CHANNEL id="124" name="KaskSollTmp_1" unit="°C"/>
<CHANNEL id="125" name="KaskSollTmp_2" unit="°C"/>
<CHANNEL id="126" name="KaskSollTmp_3" unit="°C"/>
<CHANNEL id="127" name="KaskSollTmp_4" unit="°C"/>
<CHANNEL id="128" name="KaskIstTmp_1" unit="°C"/>
<CHANNEL id="129" name="KaskIstTmp_2" unit="°C"/>
<CHANNEL id="130" name="KaskIstTmp_3" unit="°C"/>
<CHANNEL id="131" name="KaskIstTmp_4" unit="°C"/>
<CHANNEL id="132" name="T Spülung" unit="°C"/>
<CHANNEL id="133" name="DiffReg S1" unit="°C"/>
<CHANNEL id="134" name="DiffReg S2" unit="°C"/>
<CHANNEL id="135" name="TVG" unit="°C"/>
<CHANNEL id="136" name="WMZ_1_TVL" unit="°C"/>
<CHANNEL id="137" name="WMZ_1_TRL" unit="°C"/>
<CHANNEL id="138" name="WMZ_1_PWR" unit="kW"/>
<CHANNEL id="139" name="WMZ_1_FLOW" unit="l/h"/>
<CHANNEL id="140" name="WMZ_2_TVL" unit="°C"/>
<CHANNEL id="141" name="WMZ_2_TRL" unit="°C"/>
<CHANNEL id="142" name="WMZ_2_PWR" unit="kW"/>
<CHANNEL id="143" name="WMZ_2_FLOW" unit="l/h"/>
<CHANNEL id="144" name="WMZ_3_TVL" unit="°C"/>
<CHANNEL id="145" name="WMZ_3_TRL" unit="°C"/>
<CHANNEL id="146" name="WMZ_3_PWR" unit="kW"/>
<CHANNEL id="147" name="WMZ_3_FLOW" unit="l/h"/>
<CHANNEL id="148" name="WMZ_4_TVL" unit="°C"/>
<CHANNEL id="149" name="WMZ_4_TRL" unit="°C"/>
<CHANNEL id="150" name="WMZ_4_PWR" unit="kW"/>
<CHANNEL id="151" name="WMZ_4_FLOW" unit="l/h"/>
<CHANNEL id="152" name="WMZ_5_TVL" unit="°C"/>
<CHANNEL id="153" name="WMZ_5_TRL" unit="°C"/>
<CHANNEL id="154" name="WMZ_5_PWR" unit="kW"/>
<CHANNEL id="155" name="WMZ_5_FLOW" unit="l/h"/>
<CHANNEL id="156" name="WMZ_6_TVL" unit="°C"/>
<CHANNEL id="157" name="WMZ_6_TRL" unit="°C"/>
<CHANNEL id="158" name="WMZ_6_PWR" unit="kW"/>
<CHANNEL id="159" name="WMZ_6_FLOW" unit="l/h"/>
<CHANNEL id="160" name="FWS1 Anf." unit="°C"/>
<CHANNEL id="161" name="FWS1 Pumpe" unit="%"/>
<CHANNEL id="162" name="FWS1 Leist" unit="kW"/>
<CHANNEL id="163" name="FWS1 T" unit="°C"/>
<CHANNEL id="164" name="FWS1 D" unit="l/min"/>
<CHANNEL id="165" name="FWS2 Anf." unit="°C"/>
<CHANNEL id="166" name="FWS2 Pumpe" unit="%"/>
<CHANNEL id="167" name="FWS2 Leist" unit="kW"/>
<CHANNEL id="168" name="FWS2 T" unit="°C"/>
<CHANNEL id="169" name="FWS2 D" unit="l/min"/>
<CHANNEL id="170" name="FWS3 Anf." unit="°C"/>
<CHANNEL id="171" name="FWS3 Pumpe" unit="%"/>
<CHANNEL id="172" name="FWS3 Leist" unit="kW"/>
<CHANNEL id="173" name="FWS3 T" unit="°C"/>
<CHANNEL id="174" name="FWS3 D" unit="l/min"/>
<CHANNEL id="175" name="FWS4 Anf." unit="°C"/>
<CHANNEL id="176" name="FWS4 Pumpe" unit="%"/>
<CHANNEL id="177" name="FWS4 Leist" unit="kW"/>
<CHANNEL id="178" name="FWS4 T" unit="°C"/>
<CHANNEL id="179" name="FWS4 D" unit="l/min"/>
<CHANNEL id="180" name="DiffReg2 S3" unit="°C"/>
<CHANNEL id="181" name="DiffReg2 S4" unit="°C"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Stb"/>
<CHANNEL id="0" bit="1" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="Es Rein Endl"/>
<CHANNEL id="0" bit="4" name="HKPA"/>
<CHANNEL id="0" bit="5" name="MAA"/>
<CHANNEL id="0" bit="6" name="MAZ"/>
<CHANNEL id="0" bit="7" name="HKP1"/>
<CHANNEL id="0" bit="8" name="M1A"/>
<CHANNEL id="0" bit="9" name="M1Z"/>
<CHANNEL id="0" bit="10" name="HKP2"/>
<CHANNEL id="0" bit="11" name="M2A"/>
<CHANNEL id="0" bit="12" name="M2Z"/>
<CHANNEL id="0" bit="13" name="Störung"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="RLm_auf"/>
<CHANNEL id="1" bit="13" name="RLm_zu"/>
<CHANNEL id="1" bit="14" name="RL Pumpe"/>
<CHANNEL id="2" bit="0" name="BPA"/>
<CHANNEL id="2" bit="1" name="BP1"/>
<CHANNEL id="2" bit="2" name="BP2"/>
<CHANNEL id="2" bit="3" name="BP3"/>
<CHANNEL id="2" bit="4" name="BZPA"/>
<CHANNEL id="2" bit="5" name="BZP1"/>
<CHANNEL id="2" bit="6" name="BZP2"/>
<CHANNEL id="2" bit="7" name="BZP3"/>
<CHANNEL id="2" bit="8" name="EHKP"/>
<CHANNEL id="2" bit="9" name="EHKP2"/>
<CHANNEL id="2" bit="10" name="EHKP3"/>
<CHANNEL id="2" bit="11" name="EHK Anf"/>
<CHANNEL id="2" bit="12" name="EHK Anf2"/>
<CHANNEL id="2" bit="13" name="EHK Anf3"/>
<CHANNEL id="3" bit="0" name="HKP3"/>
<CHANNEL id="3" bit="1" name="M3A"/>
<CHANNEL id="3" bit="2" name="M3Z"/>
<CHANNEL id="3" bit="3" name="HKP4"/>
<CHANNEL id="3" bit="4" name="M4A"/>
<CHANNEL id="3" bit="5" name="M4Z"/>
<CHANNEL id="3" bit="6" name="HKP5"/>
<CHANNEL id="3" bit="7" name="M5A"/>
<CHANNEL id="3" bit="8" name="M5Z"/>
<CHANNEL id="3" bit="9" name="HKP6"/>
<CHANNEL id="3" bit="10" name="M6A"/>
<CHANNEL id="3" bit="11" name="M6Z"/>
<CHANNEL id="3" bit="13" name="PuffP"/>
<CHANNEL id="3" bit="14" name="Entasch gesp."/>
<CHANNEL id="3" bit="15" name="ATW"/>
<CHANNEL id="4" bit="8" name="KASK1 Run"/>
<CHANNEL id="4" bit="9" name="KASK2 Run"/>
<CHANNEL id="4" bit="10" name="KASK3 Run"/>
<CHANNEL id="4" bit="11" name="KASK4 Run"/>
<CHANNEL id="4" bit="12" name="FW Freig."/>
<CHANNEL id="4" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="4" bit="14" name="HKV"/>
<CHANNEL id="4" bit="15" name="FLP"/>
<CHANNEL id="5" bit="5" name="Netztrafo"/>
<CHANNEL id="5" bit="6" name="Netzrelais"/>
<CHANNEL id="5" bit="7" name="Lagerraum"/>
<CHANNEL id="5" bit="8" name="Aschebox"/>
<CHANNEL id="6" bit="0" name="gFlP"/>
<CHANNEL id="6" bit="1" name="gFlM auf"/>
<CHANNEL id="6" bit="2" name="gFlM zu"/>
<CHANNEL id="6" bit="4" name="Spülung Aktiv"/>
<CHANNEL id="7" bit="0" name="DReg P1"/>
<CHANNEL id="7" bit="1" name="DReg P2"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="4" name="Oel Out"/>
<CHANNEL id="7" bit="5" name="DReg2 P1"/>
<CHANNEL id="7" bit="6" name="DReg2 P2"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="8" name="DReg2 Mi zu"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Community contribution. Source: IP-HargassnerIntegration.
    "hsv_classic_v14_0_d": (
        "HSV / Classic, V14.0d (171 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="ZK"/>
<CHANNEL id="1" name="O2" unit="%"/>
<CHANNEL id="2" name="O2soll" unit="%"/>
<CHANNEL id="3" name="TK" unit="°C"/>
<CHANNEL id="4" name="TKsoll" unit="°C"/>
<CHANNEL id="5" name="TRG" unit="°C"/>
<CHANNEL id="6" name="Taus" unit="°C"/>
<CHANNEL id="7" name="TA Gem." unit="°C"/>
<CHANNEL id="8" name="TPo" unit="°C"/>
<CHANNEL id="9" name="TPm" unit="°C"/>
<CHANNEL id="10" name="TPu" unit="°C"/>
<CHANNEL id="11" name="TFW" unit="°C"/>
<CHANNEL id="12" name="TRL" unit="°C"/>
<CHANNEL id="13" name="TRLsoll" unit="°C"/>
<CHANNEL id="14" name="RLP" unit="%"/>
<CHANNEL id="15" name="Tplat" unit="°C"/>
<CHANNEL id="16" name="TVL_A" unit="°C"/>
<CHANNEL id="17" name="TVLs_A" unit="°C"/>
<CHANNEL id="18" name="TRA" unit="°C"/>
<CHANNEL id="19" name="TBA" unit="°C"/>
<CHANNEL id="20" name="TBs_A" unit="°C"/>
<CHANNEL id="21" name="TVL_1" unit="°C"/>
<CHANNEL id="22" name="TVL_2" unit="°C"/>
<CHANNEL id="23" name="TVLs_1" unit="°C"/>
<CHANNEL id="24" name="TVLs_2" unit="°C"/>
<CHANNEL id="25" name="TR1" unit="°C"/>
<CHANNEL id="26" name="TR2" unit="°C"/>
<CHANNEL id="27" name="TB1" unit="°C"/>
<CHANNEL id="28" name="TBs_1" unit="°C"/>
<CHANNEL id="29" name="TVL_3" unit="°C"/>
<CHANNEL id="30" name="TVL_4" unit="°C"/>
<CHANNEL id="31" name="TVLs_3" unit="°C"/>
<CHANNEL id="32" name="TVLs_4" unit="°C"/>
<CHANNEL id="33" name="TR3" unit="°C"/>
<CHANNEL id="34" name="TR4" unit="°C"/>
<CHANNEL id="35" name="TB2" unit="°C"/>
<CHANNEL id="36" name="TBs_2" unit="°C"/>
<CHANNEL id="37" name="TVL_5" unit="°C"/>
<CHANNEL id="38" name="TVL_6" unit="°C"/>
<CHANNEL id="39" name="TVLs_5" unit="°C"/>
<CHANNEL id="40" name="TVLs_6" unit="°C"/>
<CHANNEL id="41" name="TR5" unit="°C"/>
<CHANNEL id="42" name="TR6" unit="°C"/>
<CHANNEL id="43" name="TB3" unit="°C"/>
<CHANNEL id="44" name="TBs_3" unit="°C"/>
<CHANNEL id="45" name="TRs_A" unit="°C"/>
<CHANNEL id="46" name="TRs_1" unit="°C"/>
<CHANNEL id="47" name="TRs_2" unit="°C"/>
<CHANNEL id="48" name="TRs_3" unit="°C"/>
<CHANNEL id="49" name="TRs_4" unit="°C"/>
<CHANNEL id="50" name="TRs_5" unit="°C"/>
<CHANNEL id="51" name="TRs_6" unit="°C"/>
<CHANNEL id="52" name="SZs" unit="%"/>
<CHANNEL id="53" name="SZ" unit="%"/>
<CHANNEL id="54" name="KeBrstScale" unit="%"/>
<CHANNEL id="55" name="ESRegler" unit="%"/>
<CHANNEL id="56" name="ESsoll" unit="%"/>
<CHANNEL id="57" name="I Es" unit="mA"/>
<CHANNEL id="58" name="I Ra" unit="mA"/>
<CHANNEL id="59" name="I Aa" unit="mA"/>
<CHANNEL id="60" name="I Sr" unit="mA"/>
<CHANNEL id="61" name="I Rein" unit="mA"/>
<CHANNEL id="62" name="U_Lambda" unit="mV"/>
<CHANNEL id="63" name="MWZ Vorl." unit="°C"/>
<CHANNEL id="64" name="MWZ Rueckl." unit="°C"/>
<CHANNEL id="65" name="MWZ Durchf."/>
<CHANNEL id="66" name="MWZ Leist." unit="KW"/>
<CHANNEL id="67" name="VFS Flow" unit="l/min"/>
<CHANNEL id="68" name="VFS Temp" unit="°C"/>
<CHANNEL id="69" name="IO32 VL" unit="°C"/>
<CHANNEL id="70" name="SR motor"/>
<CHANNEL id="71" name="SRpos ist"/>
<CHANNEL id="72" name="SR mode"/>
<CHANNEL id="73" name="KaskSollTmp_1" unit="°C"/>
<CHANNEL id="74" name="KaskSollTmp_2" unit="°C"/>
<CHANNEL id="75" name="KaskSollTmp_3" unit="°C"/>
<CHANNEL id="76" name="KaskSollTmp_4" unit="°C"/>
<CHANNEL id="77" name="KaskIstTmp_1" unit="°C"/>
<CHANNEL id="78" name="KaskIstTmp_2" unit="°C"/>
<CHANNEL id="79" name="KaskIstTmp_3" unit="°C"/>
<CHANNEL id="80" name="KaskIstTmp_4" unit="°C"/>
<CHANNEL id="81" name="UsePos"/>
<CHANNEL id="82" name="UseMotSoll" unit="mm"/>
<CHANNEL id="83" name="UseMotIst" unit="mm"/>
<CHANNEL id="84" name="HKZustand_A"/>
<CHANNEL id="85" name="HKZustand_1"/>
<CHANNEL id="86" name="HKZustand_2"/>
<CHANNEL id="87" name="HKZustand_3"/>
<CHANNEL id="88" name="HKZustand_4"/>
<CHANNEL id="89" name="HKZustand_5"/>
<CHANNEL id="90" name="HKZustand_6"/>
<CHANNEL id="91" name="BoiZustand_A"/>
<CHANNEL id="92" name="BoiZustand_1"/>
<CHANNEL id="93" name="BoiZustand_2"/>
<CHANNEL id="94" name="BoiZustand_3"/>
<CHANNEL id="95" name="PuffZustand"/>
<CHANNEL id="96" name="Puffer_soll" unit="°C"/>
<CHANNEL id="97" name="Mode Fw"/>
<CHANNEL id="98" name="Einschubschn. BSZ"/>
<CHANNEL id="99" name="Verbrauchszähler" unit="kg"/>
<CHANNEL id="100" name="FRA Zustand"/>
<CHANNEL id="101" name="FR1 Zustand"/>
<CHANNEL id="102" name="FR2 Zustand"/>
<CHANNEL id="103" name="FR3 Zustand"/>
<CHANNEL id="104" name="FR4 Zustand"/>
<CHANNEL id="105" name="FR5 Zustand"/>
<CHANNEL id="106" name="FR6 Zustand"/>
<CHANNEL id="107" name="Ext.HK Soll"/>
<CHANNEL id="108" name="Ext.HK Soll_2"/>
<CHANNEL id="109" name="Ext.HK Soll_3"/>
<CHANNEL id="110" name="Höchste Anf"/>
<CHANNEL id="111" name="LZ LB seit Ent." unit="Min"/>
<CHANNEL id="112" name="LZ ES seit Füll." unit="Min"/>
<CHANNEL id="113" name="Anzahl Entasch."/>
<CHANNEL id="114" name="Anzahl SR Beweg."/>
<CHANNEL id="115" name="Lagerstand" unit="kg"/>
<CHANNEL id="116" name="KaskLZLeisMin_1" unit="Min"/>
<CHANNEL id="117" name="KaskLZLeisMin_2" unit="Min"/>
<CHANNEL id="118" name="KaskLZLeisMin_3" unit="Min"/>
<CHANNEL id="119" name="KaskLZLeisMin_4" unit="Min"/>
<CHANNEL id="120" name="KaskLZLeisMax_1" unit="Min"/>
<CHANNEL id="121" name="KaskLZLeisMax_2" unit="Min"/>
<CHANNEL id="122" name="KaskLZLeisMax_3" unit="Min"/>
<CHANNEL id="123" name="KaskLZLeisMax_4" unit="Min"/>
<CHANNEL id="124" name="Kask LZLeist_1" unit="h"/>
<CHANNEL id="125" name="Kask LZLeist_2" unit="h"/>
<CHANNEL id="126" name="Kask LZLeist_3" unit="h"/>
<CHANNEL id="127" name="Kask LZLeist_4" unit="h"/>
<CHANNEL id="128" name="AIN17" unit="V"/>
<CHANNEL id="129" name="BRT" unit="°C"/>
<CHANNEL id="130" name="IO32 522" unit="mV"/>
<CHANNEL id="131" name="IO32 509" unit="mV"/>
<CHANNEL id="132" name="IO32 510" unit="mV"/>
<CHANNEL id="133" name="IO32 517" unit="°C"/>
<CHANNEL id="134" name="Leistung" unit="%"/>
<CHANNEL id="135" name="KasEntaschFreigabe"/>
<CHANNEL id="136" name="I_Lambda" unit="mA"/>
<CHANNEL id="137" name="TRA_A" unit="°C"/>
<CHANNEL id="138" name="TRA_1" unit="°C"/>
<CHANNEL id="139" name="TRA_2" unit="°C"/>
<CHANNEL id="140" name="TRA_3" unit="°C"/>
<CHANNEL id="141" name="TRA_4" unit="°C"/>
<CHANNEL id="142" name="TRA_5" unit="°C"/>
<CHANNEL id="143" name="TRA_6" unit="°C"/>
<CHANNEL id="144" name="U_lambda_soll" unit="mV"/>
<CHANNEL id="145" name="BRT Soll" unit="°C"/>
<CHANNEL id="146" name="Anf. HKR1" unit="°C"/>
<CHANNEL id="147" name="Anf. HKR2" unit="°C"/>
<CHANNEL id="148" name="Anf. HKR3" unit="°C"/>
<CHANNEL id="149" name="Anf. HKR4" unit="°C"/>
<CHANNEL id="150" name="Anf. HKR5" unit="°C"/>
<CHANNEL id="151" name="Anf. HKR6" unit="°C"/>
<CHANNEL id="152" name="Anf. HKR7" unit="°C"/>
<CHANNEL id="153" name="Anf. HKR8" unit="°C"/>
<CHANNEL id="154" name="IO32 521" unit="mV"/>
<CHANNEL id="155" name="BSZ_STEUERUNG" unit="h"/>
<CHANNEL id="156" name="BSZ_HEIZUNG" unit="h"/>
<CHANNEL id="157" name="BSZ_ZUENDUNG" unit="h"/>
<CHANNEL id="158" name="BSZ_SZ" unit="h"/>
<CHANNEL id="159" name="BSZ_AUSTRAG" unit="h"/>
<CHANNEL id="160" name="Regler K"/>
<CHANNEL id="161" name="BSZ_HEIZUNG_UPD" unit="h"/>
<CHANNEL id="162" name="BSZ_ZUENDUNGEN"/>
<CHANNEL id="163" name="BSZ_LEIST_90" unit="h"/>
<CHANNEL id="164" name="BSZ_GLUTERH" unit="h"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Stb"/>
<CHANNEL id="0" bit="1" name="Fuellstand"/>
<CHANNEL id="0" bit="3" name="Es Rein Endl"/>
<CHANNEL id="0" bit="4" name="HKPA"/>
<CHANNEL id="0" bit="5" name="MAA"/>
<CHANNEL id="0" bit="6" name="MAZ"/>
<CHANNEL id="0" bit="7" name="HKP1"/>
<CHANNEL id="0" bit="8" name="M1A"/>
<CHANNEL id="0" bit="9" name="M1Z"/>
<CHANNEL id="0" bit="10" name="HKP2"/>
<CHANNEL id="0" bit="11" name="M2A"/>
<CHANNEL id="0" bit="12" name="M2Z"/>
<CHANNEL id="0" bit="13" name="Störung"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="RLm_auf"/>
<CHANNEL id="1" bit="13" name="RLm_zu"/>
<CHANNEL id="1" bit="14" name="RL Pumpe"/>
<CHANNEL id="2" bit="0" name="BPA"/>
<CHANNEL id="2" bit="1" name="BP1"/>
<CHANNEL id="2" bit="2" name="BP2"/>
<CHANNEL id="2" bit="3" name="BP3"/>
<CHANNEL id="2" bit="4" name="BZPA"/>
<CHANNEL id="2" bit="5" name="BZP1"/>
<CHANNEL id="2" bit="6" name="BZP2"/>
<CHANNEL id="2" bit="7" name="BZP3"/>
<CHANNEL id="2" bit="8" name="EHKP"/>
<CHANNEL id="2" bit="9" name="EHKP2"/>
<CHANNEL id="2" bit="10" name="EHKP3"/>
<CHANNEL id="2" bit="11" name="EHK Anf"/>
<CHANNEL id="2" bit="12" name="EHK Anf2"/>
<CHANNEL id="2" bit="13" name="EHK Anf3"/>
<CHANNEL id="3" bit="0" name="HKP3"/>
<CHANNEL id="3" bit="1" name="M3A"/>
<CHANNEL id="3" bit="2" name="M3Z"/>
<CHANNEL id="3" bit="3" name="HKP4"/>
<CHANNEL id="3" bit="4" name="M4A"/>
<CHANNEL id="3" bit="5" name="M4Z"/>
<CHANNEL id="3" bit="6" name="HKP5"/>
<CHANNEL id="3" bit="7" name="M5A"/>
<CHANNEL id="3" bit="8" name="M5Z"/>
<CHANNEL id="3" bit="9" name="HKP6"/>
<CHANNEL id="3" bit="10" name="M6A"/>
<CHANNEL id="3" bit="11" name="M6Z"/>
<CHANNEL id="3" bit="12" name="Use FuellDis"/>
<CHANNEL id="3" bit="13" name="PuffP"/>
<CHANNEL id="3" bit="14" name="Entasch gesp."/>
<CHANNEL id="3" bit="15" name="ATW"/>
<CHANNEL id="4" bit="0" name="KASK1 MinLeist"/>
<CHANNEL id="4" bit="1" name="KASK2 MinLeist"/>
<CHANNEL id="4" bit="2" name="KASK3 MinLeist"/>
<CHANNEL id="4" bit="3" name="KASK4 MinLeist"/>
<CHANNEL id="4" bit="4" name="KASK1 MaxLeist"/>
<CHANNEL id="4" bit="5" name="KASK2 MaxLeist"/>
<CHANNEL id="4" bit="6" name="KASK3 MaxLeist"/>
<CHANNEL id="4" bit="7" name="KASK4 MaxLeist"/>
<CHANNEL id="4" bit="8" name="KASK1 Run"/>
<CHANNEL id="4" bit="9" name="KASK2 Run"/>
<CHANNEL id="4" bit="10" name="KASK3 Run"/>
<CHANNEL id="4" bit="11" name="KASK4 Run"/>
<CHANNEL id="4" bit="12" name="FW Freig."/>
<CHANNEL id="4" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="4" bit="14" name="HKV"/>
<CHANNEL id="4" bit="15" name="FLP"/>
<CHANNEL id="5" bit="0" name="KASK1 AschAnf"/>
<CHANNEL id="5" bit="1" name="KASK2 AschAnf"/>
<CHANNEL id="5" bit="2" name="KASK3 AschAnf"/>
<CHANNEL id="5" bit="3" name="KASK4 AschAnf"/>
<CHANNEL id="5" bit="4" name="Freig Entasch"/>
<CHANNEL id="5" bit="5" name="Netztrafo"/>
<CHANNEL id="5" bit="6" name="Netzrelais"/>
<CHANNEL id="5" bit="7" name="Lagerraum"/>
<CHANNEL id="5" bit="8" name="Aschebox"/>
<CHANNEL id="5" bit="9" name="LambdaOk"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
    # Community contribution. Source: IP-HargassnerIntegration.
    "nano_v40_0_az15": (
        "Nano, V40.0HAR.az15 (157 values)",
        """
<DAQPRJ>
<ANALOG>
<CHANNEL id="0" name="Programm" dop="0"/>
<CHANNEL id="1" name="Störungs Nr" dop="0"/>
<CHANNEL id="2" name="ZK" dop="0"/>
<CHANNEL id="3" name="O2" unit="%"/>
<CHANNEL id="4" name="O2soll" unit="%"/>
<CHANNEL id="5" name="TK" unit="°C"/>
<CHANNEL id="6" name="TKsoll" unit="°C"/>
<CHANNEL id="7" name="TRL" unit="°C"/>
<CHANNEL id="8" name="TRLsoll" unit="°C" dop="0"/>
<CHANNEL id="9" name="Spreizung" unit="°C"/>
<CHANNEL id="10" name="RLP/PuffPumpe" unit="%"/>
<CHANNEL id="11" name="TRG" unit="°C"/>
<CHANNEL id="12" name="SZist" unit="%" dop="0"/>
<CHANNEL id="13" name="SZsoll" unit="%"/>
<CHANNEL id="14" name="TPo" unit="°C"/>
<CHANNEL id="15" name="TPm" unit="°C"/>
<CHANNEL id="16" name="TPu" unit="°C"/>
<CHANNEL id="17" name="Puff Füllgrad" unit="%" dop="0"/>
<CHANNEL id="18" name="Puffer_soll oben" unit="°C" dop="0"/>
<CHANNEL id="19" name="Puffer_soll unten" unit="°C" dop="0"/>
<CHANNEL id="20" name="PuffZustand" dop="0"/>
<CHANNEL id="21" name="Max Anf ZenPuf" unit="°C" dop="0"/>
<CHANNEL id="22" name="Max Anf Kessel" dop="0"/>
<CHANNEL id="23" name="TFW" unit="°C" dop="0"/>
<CHANNEL id="24" name="Leistung" unit="%" dop="0"/>
<CHANNEL id="25" name="ESsoll" unit="%"/>
<CHANNEL id="26" name="ESRegler" unit="%" dop="0"/>
<CHANNEL id="27" name="min.Leist.TRG" unit="%"/>
<CHANNEL id="28" name="max.Leist.TRG" unit="%"/>
<CHANNEL id="29" name="max.Leist.Fuell" unit="%"/>
<CHANNEL id="30" name="max.Leist.TPO" unit="%"/>
<CHANNEL id="31" name="I Es" unit="mA" dop="0"/>
<CHANNEL id="32" name="I Ra" unit="mA" dop="0"/>
<CHANNEL id="33" name="I Aa" unit="mA" dop="0"/>
<CHANNEL id="34" name="I Rein" unit="mA" dop="0"/>
<CHANNEL id="35" name="BLDC_ES ist" unit="rpm" dop="0"/>
<CHANNEL id="36" name="BLDC_ES soll" unit="rpm" dop="0"/>
<CHANNEL id="37" name="PLKsoll" unit="%" dop="0"/>
<CHANNEL id="38" name="PLK" unit="%" dop="0"/>
<CHANNEL id="39" name="GBF soll" unit="°" dop="0"/>
<CHANNEL id="40" name="GBF" unit="°" dop="0"/>
<CHANNEL id="41" name="RostPos" unit="°" dop="0"/>
<CHANNEL id="42" name="LZ ES seit Füll." unit="Min" dop="0"/>
<CHANNEL id="43" name="LZ LB seit Ent." unit="Min" dop="0"/>
<CHANNEL id="44" name="Anzahl Entasch." dop="0"/>
<CHANNEL id="45" name="Lagerstand" unit="kg" dop="0"/>
<CHANNEL id="46" name="Verbrauchszähler" unit="kg" dop="0"/>
<CHANNEL id="47" name="Heiz P Lambda" unit="W" dop="2"/>
<CHANNEL id="48" name="Heiz U Lambda" unit="V" dop="2"/>
<CHANNEL id="49" name="Heiz I Lambda" unit="mA" dop="0"/>
<CHANNEL id="50" name="U_Lambda" unit="mV"/>
<CHANNEL id="51" name="U Netzteil" unit="mV" dop="0"/>
<CHANNEL id="52" name="T Spülung" unit="°C"/>
<CHANNEL id="53" name="BRT" unit="°C"/>
<CHANNEL id="54" name="Tplat" unit="°C" dop="0"/>
<CHANNEL id="55" name="TVG" unit="°C"/>
<CHANNEL id="56" name="TVG2" unit="°C"/>
<CHANNEL id="57" name="AIN17" unit="V"/>
<CHANNEL id="58" name="Effizienz" unit="%"/>
<CHANNEL id="59" name="Taus" unit="°C"/>
<CHANNEL id="60" name="TA Gem." unit="°C"/>
<CHANNEL id="61" name="Verbl. Zeit Rein" unit="h" dop="0"/>
<CHANNEL id="62" name="ExtHK Solltmp." unit="°C" dop="0"/>
<CHANNEL id="63" name="TVL_A" unit="°C"/>
<CHANNEL id="64" name="TVLs_A" unit="°C" dop="0"/>
<CHANNEL id="65" name="TRA_A" unit="°C"/>
<CHANNEL id="66" name="TRs_A" unit="°C"/>
<CHANNEL id="67" name="HKZustand_A" dop="0"/>
<CHANNEL id="68" name="FRA Zustand" dop="0"/>
<CHANNEL id="69" name="HKPA Status" dop="0"/>
<CHANNEL id="70" name="TVL_1" unit="°C"/>
<CHANNEL id="71" name="TVLs_1" unit="°C" dop="0"/>
<CHANNEL id="72" name="TRA_1" unit="°C"/>
<CHANNEL id="73" name="TRs_1" unit="°C"/>
<CHANNEL id="74" name="HKZustand_1" dop="0"/>
<CHANNEL id="75" name="FR1 Zustand" dop="0"/>
<CHANNEL id="76" name="HKP1 Status" dop="0"/>
<CHANNEL id="77" name="TVL_2" unit="°C"/>
<CHANNEL id="78" name="TVLs_2" unit="°C" dop="0"/>
<CHANNEL id="79" name="TRA_2" unit="°C"/>
<CHANNEL id="80" name="TRs_2" unit="°C"/>
<CHANNEL id="81" name="HKZustand_2" dop="0"/>
<CHANNEL id="82" name="FR2 Zustand" dop="0"/>
<CHANNEL id="83" name="HKP2 Status" dop="0"/>
<CHANNEL id="84" name="TVL_B" unit="°C"/>
<CHANNEL id="85" name="TVLs_B" unit="°C" dop="0"/>
<CHANNEL id="86" name="TRA_B" unit="°C"/>
<CHANNEL id="87" name="TRs_B" unit="°C"/>
<CHANNEL id="88" name="HKZustand_B" dop="0"/>
<CHANNEL id="89" name="FRB Zustand" dop="0"/>
<CHANNEL id="90" name="HKPB Status" dop="0"/>
<CHANNEL id="91" name="TBA" unit="°C"/>
<CHANNEL id="92" name="TBs_A" unit="°C" dop="0"/>
<CHANNEL id="93" name="TB1" unit="°C"/>
<CHANNEL id="94" name="TBs_1" unit="°C" dop="0"/>
<CHANNEL id="95" name="TBB" unit="°C"/>
<CHANNEL id="96" name="TBs_B" unit="°C" dop="0"/>
<CHANNEL id="97" name="HKR Anf" unit="°C"/>
<CHANNEL id="98" name="Anf. HKR0" unit="°C" dop="0"/>
<CHANNEL id="99" name="Anf. HKR1" unit="°C" dop="0"/>
<CHANNEL id="100" name="Anf. HKR2" unit="°C" dop="0"/>
<CHANNEL id="101" name="Anf. HKR3" unit="°C" dop="0"/>
<CHANNEL id="102" name="Anf. HKR4" unit="°C" dop="0"/>
<CHANNEL id="103" name="Anf. HKR5" unit="°C" dop="0"/>
<CHANNEL id="104" name="Anf. HKR6" unit="°C" dop="0"/>
<CHANNEL id="105" name="Anf. HKR7" unit="°C" dop="0"/>
<CHANNEL id="106" name="Anf. HKR8" unit="°C" dop="0"/>
<CHANNEL id="107" name="Anf. HKR9" unit="°C" dop="0"/>
<CHANNEL id="108" name="Anf. HKR10" unit="°C" dop="0"/>
<CHANNEL id="109" name="Anf. HKR11" unit="°C" dop="0"/>
<CHANNEL id="110" name="Anf. HKR12" unit="°C" dop="0"/>
<CHANNEL id="111" name="Anf. HKR13" unit="°C" dop="0"/>
<CHANNEL id="112" name="Anf. HKR14" unit="°C" dop="0"/>
<CHANNEL id="113" name="Anf. HKR15" unit="°C" dop="0"/>
<CHANNEL id="114" name="KaskSollTmp_1" unit="°C" dop="0"/>
<CHANNEL id="115" name="KaskSollTmp_2" unit="°C" dop="0"/>
<CHANNEL id="116" name="KaskSollTmp_3" unit="°C" dop="0"/>
<CHANNEL id="117" name="KaskSollTmp_4" unit="°C" dop="0"/>
<CHANNEL id="118" name="KaskIstTmp_1" unit="°C" dop="0"/>
<CHANNEL id="119" name="KaskIstTmp_2" unit="°C" dop="0"/>
<CHANNEL id="120" name="KaskIstTmp_3" unit="°C" dop="0"/>
<CHANNEL id="121" name="KaskIstTmp_4" unit="°C" dop="0"/>
<CHANNEL id="122" name="KaskLZLeisMin_1" unit="Min" dop="0"/>
<CHANNEL id="123" name="KaskLZLeisMin_2" unit="Min" dop="0"/>
<CHANNEL id="124" name="KaskLZLeisMin_3" unit="Min" dop="0"/>
<CHANNEL id="125" name="KaskLZLeisMin_4" unit="Min" dop="0"/>
<CHANNEL id="126" name="KaskLZLeisMax_1" unit="Min" dop="0"/>
<CHANNEL id="127" name="KaskLZLeisMax_2" unit="Min" dop="0"/>
<CHANNEL id="128" name="KaskLZLeisMax_3" unit="Min" dop="0"/>
<CHANNEL id="129" name="KaskLZLeisMax_4" unit="Min" dop="0"/>
<CHANNEL id="130" name="Kask LZLeist_1" unit="h" dop="0"/>
<CHANNEL id="131" name="Kask LZLeist_2" unit="h" dop="0"/>
<CHANNEL id="132" name="Kask LZLeist_3" unit="h" dop="0"/>
<CHANNEL id="133" name="Kask LZLeist_4" unit="h" dop="0"/>
<CHANNEL id="134" name="UsePos" dop="0"/>
<CHANNEL id="135" name="AUPSoll" unit="mm"/>
<CHANNEL id="136" name="AUPIst" unit="mm"/>
<CHANNEL id="137" name="AUPStrom" unit="mA"/>
<CHANNEL id="138" name="eCleaner 1 U-HV" unit="kV"/>
<CHANNEL id="139" name="eCleaner 1 U-HVs" unit="kV"/>
<CHANNEL id="140" name="eCleaner 1 I-Elek" unit="µA"/>
<CHANNEL id="141" name="eCleaner 1 U-ZK" unit="V"/>
<CHANNEL id="142" name="eCleaner 1 U-NT" unit="V"/>
<CHANNEL id="143" name="eCleaner 1 I-NT" unit="mA"/>
<CHANNEL id="144" name="eCleaner 1 Max_U-HV" unit="kV"/>
<CHANNEL id="145" name="eCleaner 1 Temp" unit="°C"/>
<CHANNEL id="146" name="eCleaner 1 Ueberschlag" dop="0"/>
<CHANNEL id="147" name="eCleaner 1 Leistung" unit="W" dop="0"/>
<CHANNEL id="148" name="Wasserdruck" unit="bar" dop="2"/>
</ANALOG>
<DIGITAL>
<CHANNEL id="0" bit="0" name="Störung"/>
<CHANNEL id="0" bit="1" name="Störung AFM"/>
<CHANNEL id="0" bit="2" name="Stb"/>
<CHANNEL id="0" bit="3" name="Fuellstand"/>
<CHANNEL id="0" bit="4" name="RLm_auf"/>
<CHANNEL id="0" bit="5" name="RLm_zu"/>
<CHANNEL id="0" bit="6" name="TKS"/>
<CHANNEL id="0" bit="10" name="WS freig."/>
<CHANNEL id="0" bit="11" name="Akt. Code"/>
<CHANNEL id="0" bit="14" name="FW Freig."/>
<CHANNEL id="0" bit="15" name="gFlP"/>
<CHANNEL id="0" bit="16" name="gFlM auf"/>
<CHANNEL id="0" bit="17" name="gFlM zu"/>
<CHANNEL id="0" bit="18" name="gFl2P"/>
<CHANNEL id="0" bit="19" name="gFl2M auf"/>
<CHANNEL id="0" bit="20" name="gFl2M zu"/>
<CHANNEL id="1" bit="0" name="L Heiz."/>
<CHANNEL id="1" bit="1" name="Z Heiz."/>
<CHANNEL id="1" bit="2" name="Z Geb."/>
<CHANNEL id="1" bit="3" name="AA Run"/>
<CHANNEL id="1" bit="4" name="AA Dir"/>
<CHANNEL id="1" bit="5" name="ES Run"/>
<CHANNEL id="1" bit="6" name="ES Dir"/>
<CHANNEL id="1" bit="7" name="AS Saug"/>
<CHANNEL id="1" bit="8" name="AS RA Run"/>
<CHANNEL id="1" bit="9" name="AS RA Dir"/>
<CHANNEL id="1" bit="10" name="Rein En"/>
<CHANNEL id="1" bit="11" name="Rein Run"/>
<CHANNEL id="1" bit="12" name="Es Rein Endl"/>
<CHANNEL id="1" bit="13" name="sAS Anf Füll"/>
<CHANNEL id="1" bit="14" name="PLK auf"/>
<CHANNEL id="1" bit="15" name="PLK zu"/>
<CHANNEL id="1" bit="16" name="SLK auf"/>
<CHANNEL id="1" bit="17" name="SLK zu"/>
<CHANNEL id="1" bit="18" name="Geb. Relais"/>
<CHANNEL id="1" bit="19" name="Schnellladev."/>
<CHANNEL id="2" bit="0" name="HKPA"/>
<CHANNEL id="2" bit="1" name="MAA"/>
<CHANNEL id="2" bit="2" name="MAZ"/>
<CHANNEL id="2" bit="3" name="HKP1"/>
<CHANNEL id="2" bit="4" name="M1A"/>
<CHANNEL id="2" bit="5" name="M1Z"/>
<CHANNEL id="2" bit="6" name="HKP2"/>
<CHANNEL id="2" bit="7" name="M2A"/>
<CHANNEL id="2" bit="8" name="M2Z"/>
<CHANNEL id="2" bit="9" name="HKP3"/>
<CHANNEL id="2" bit="10" name="M3A"/>
<CHANNEL id="2" bit="11" name="M3Z"/>
<CHANNEL id="2" bit="12" name="HKP4"/>
<CHANNEL id="2" bit="13" name="M4A"/>
<CHANNEL id="2" bit="14" name="M4Z"/>
<CHANNEL id="2" bit="15" name="HKP5"/>
<CHANNEL id="2" bit="16" name="M5A"/>
<CHANNEL id="2" bit="17" name="M5Z"/>
<CHANNEL id="2" bit="18" name="HKP6"/>
<CHANNEL id="2" bit="19" name="M6A"/>
<CHANNEL id="2" bit="20" name="M6Z"/>
<CHANNEL id="2" bit="21" name="HKPB"/>
<CHANNEL id="2" bit="22" name="MBA"/>
<CHANNEL id="2" bit="23" name="MBZ"/>
<CHANNEL id="2" bit="24" name="HK-P Poolp"/>
<CHANNEL id="2" bit="25" name="HK-P Primp"/>
<CHANNEL id="2" bit="26" name="HK-P MA"/>
<CHANNEL id="2" bit="27" name="HK-P MZ"/>
<CHANNEL id="3" bit="0" name="BPA"/>
<CHANNEL id="3" bit="1" name="BP1"/>
<CHANNEL id="3" bit="2" name="BP2"/>
<CHANNEL id="3" bit="3" name="BP3"/>
<CHANNEL id="3" bit="4" name="BPB"/>
<CHANNEL id="3" bit="5" name="BZPA"/>
<CHANNEL id="3" bit="6" name="BZP1"/>
<CHANNEL id="3" bit="7" name="BZP2"/>
<CHANNEL id="3" bit="8" name="BZP3"/>
<CHANNEL id="3" bit="9" name="BZPB"/>
<CHANNEL id="4" bit="0" name="Aschebox"/>
<CHANNEL id="4" bit="1" name="Netztrafo"/>
<CHANNEL id="4" bit="2" name="Netzrelais"/>
<CHANNEL id="4" bit="4" name="Lagerraum"/>
<CHANNEL id="4" bit="6" name="FLP"/>
<CHANNEL id="4" bit="8" name="ATW"/>
<CHANNEL id="4" bit="9" name="Entasch gesp."/>
<CHANNEL id="4" bit="13" name="HKV"/>
<CHANNEL id="4" bit="14" name="Spülung Aktiv"/>
<CHANNEL id="4" bit="15" name="ExtHK vorh"/>
<CHANNEL id="4" bit="16" name="ExtHK_2 vorh"/>
<CHANNEL id="4" bit="17" name="ExtHK_3 vorh"/>
<CHANNEL id="4" bit="18" name="Feuerung aktiv (F2)"/>
<CHANNEL id="4" bit="19" name="Feuerung aktiv (F3)"/>
<CHANNEL id="4" bit="20" name="eCleaner 1 aktiv"/>
<CHANNEL id="4" bit="21" name="eCleaner 2 aktiv"/>
<CHANNEL id="4" bit="22" name="eCleaner AA Run"/>
<CHANNEL id="4" bit="23" name="eCleaner AA Dir"/>
<CHANNEL id="4" bit="24" name="eCleaner RR Run"/>
<CHANNEL id="4" bit="25" name="SK eCleaner 1"/>
<CHANNEL id="4" bit="26" name="SK eCleaner 2"/>
<CHANNEL id="5" bit="4" name="FS Asche"/>
<CHANNEL id="5" bit="5" name="M-AFS FS1 Run"/>
<CHANNEL id="5" bit="6" name="M-AFS FS1 Dir"/>
<CHANNEL id="5" bit="7" name="M-AFS FS2 Run"/>
<CHANNEL id="5" bit="8" name="M-AFS FS2 Dir"/>
<CHANNEL id="5" bit="9" name="M-AFS FS3 Run"/>
<CHANNEL id="5" bit="10" name="M-AFS FS3 Dir"/>
<CHANNEL id="5" bit="11" name="M-AFS FS4 Run"/>
<CHANNEL id="5" bit="12" name="M-AFS FS4 Dir"/>
<CHANNEL id="5" bit="13" name="M-AFS FS5 Run"/>
<CHANNEL id="5" bit="14" name="M-AFS FS5 Dir"/>
<CHANNEL id="5" bit="15" name="M-AFS FS6 Run"/>
<CHANNEL id="5" bit="16" name="M-AFS FS6 Dir"/>
<CHANNEL id="5" bit="17" name="M-AFS FS7 Run"/>
<CHANNEL id="5" bit="18" name="M-AFS FS7 Dir"/>
<CHANNEL id="5" bit="19" name="M-AFS FS8 Run"/>
<CHANNEL id="5" bit="20" name="M-AFS FS8 Dir"/>
<CHANNEL id="5" bit="21" name="SK M-AFS FS1"/>
<CHANNEL id="5" bit="22" name="SK M-AFS FS2"/>
<CHANNEL id="5" bit="23" name="SK M-AFS FS3"/>
<CHANNEL id="5" bit="24" name="SK M-AFS FS4"/>
<CHANNEL id="5" bit="25" name="SK M-AFS FS5"/>
<CHANNEL id="5" bit="26" name="SK M-AFS FS6"/>
<CHANNEL id="5" bit="27" name="SK M-AFS FS7"/>
<CHANNEL id="5" bit="28" name="SK M-AFS FS8"/>
<CHANNEL id="5" bit="29" name="FS Asche Gruppe 2"/>
<CHANNEL id="5" bit="30" name="FS Asche Gruppe 3"/>
<CHANNEL id="5" bit="31" name="FS Asche Gruppe 4"/>
<CHANNEL id="6" bit="0" name="ExtHK Anf"/>
<CHANNEL id="6" bit="2" name="ExtHK_2 Anf"/>
<CHANNEL id="6" bit="3" name="ExtHK_3 Anf"/>
<CHANNEL id="6" bit="4" name="ExtHK Pumpe"/>
<CHANNEL id="6" bit="6" name="ExtHK_2 Pumpe"/>
<CHANNEL id="6" bit="7" name="ExtHK_3 Pumpe"/>
<CHANNEL id="6" bit="8" name="KASK1 MinLeist"/>
<CHANNEL id="6" bit="9" name="KASK2 MinLeist"/>
<CHANNEL id="6" bit="10" name="KASK3 MinLeist"/>
<CHANNEL id="6" bit="11" name="KASK4 MinLeist"/>
<CHANNEL id="6" bit="12" name="KASK1 MaxLeist"/>
<CHANNEL id="6" bit="13" name="KASK2 MaxLeist"/>
<CHANNEL id="6" bit="14" name="KASK3 MaxLeist"/>
<CHANNEL id="6" bit="15" name="KASK4 MaxLeist"/>
<CHANNEL id="6" bit="16" name="KASK1 Run"/>
<CHANNEL id="6" bit="17" name="KASK2 Run"/>
<CHANNEL id="6" bit="18" name="KASK3 Run"/>
<CHANNEL id="6" bit="19" name="KASK4 Run"/>
<CHANNEL id="6" bit="20" name="KASK1 OK"/>
<CHANNEL id="6" bit="21" name="KASK2 OK"/>
<CHANNEL id="6" bit="22" name="KASK3 OK"/>
<CHANNEL id="6" bit="23" name="KASK4 OK"/>
<CHANNEL id="6" bit="24" name="Kask KWK Out"/>
<CHANNEL id="6" bit="25" name="Kask FW Out"/>
<CHANNEL id="6" bit="26" name="KASK KWK OK"/>
<CHANNEL id="6" bit="27" name="KASK FW OK"/>
<CHANNEL id="7" bit="0" name="DReg P2"/>
<CHANNEL id="7" bit="1" name="DReg P3"/>
<CHANNEL id="7" bit="2" name="DReg Mi auf"/>
<CHANNEL id="7" bit="3" name="DReg Mi zu"/>
<CHANNEL id="7" bit="5" name="DReg2 P2"/>
<CHANNEL id="7" bit="6" name="DReg2 Mi auf"/>
<CHANNEL id="7" bit="7" name="DReg2 Mi zu"/>
<CHANNEL id="7" bit="9" name="DReg3 P2"/>
<CHANNEL id="7" bit="10" name="DReg3 P3"/>
<CHANNEL id="7" bit="11" name="DReg3 Mi auf"/>
<CHANNEL id="7" bit="12" name="DReg3 Mi zu"/>
<CHANNEL id="7" bit="14" name="SG1/Lock aktiv"/>
<CHANNEL id="7" bit="15" name="SG2 aktiv"/>
<CHANNEL id="7" bit="16" name="Emerson Out3"/>
</DIGITAL>
</DAQPRJ>
""",
    ),
}
