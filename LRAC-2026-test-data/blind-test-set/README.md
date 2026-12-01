# Blind Test Sets for the LRAC 2.0 (2026) Challenge

This folder contains the blind test set for both challenge tracks of the LRAC Challenge 2026 (LRAC 2.0).
Details of the subjective evaluation sets can be found on the [Challenge Website](https://crowdsourcing.cisco.com/lrac-challenge/2026/evaluation).

## Folder structure

In LRAC 2.0, `track_1` and `track_2` use the same blind test set and its folder structure outlined below. Each test set folder contains audio files and a corresponding `meta.csv` file. 

```
.
├── clean_cmn
├── clean_eng
├── clean_spa
├── realworld_eng
├── simultaneous_talkers_eng
├── drt_cmn
├── drt_cmn_tone
├── drt_eng
└── drt_spa
```

## Metadata details

Each test set has a `meta.csv` file, with one row per audio file. Summaries of data sources are provided below.

### clean_cmn

Audio: `clean_cmn/` (30 files). Metadata: [`clean_cmn/meta.csv`](clean_cmn/meta.csv)

#### Data sources

- Original audio data collected by Cisco Systems via crowdsourcing on Prolific, Amazon Mechanical Turk, and Upwork and hereby open-sourced for the benefit of the speech and signal processing community under CC BY-SA 4.0 license (https://github.com/cisco/multilingual-speech-testing/blob/main/LICENSE.txt)
  - 30 files

### clean_eng

Audio: `clean_eng/` (60 files). Metadata: [`clean_eng/meta.csv`](clean_eng/meta.csv)

#### Data sources

- Original audio data collected by Cisco Systems via crowdsourcing on Prolific, Amazon Mechanical Turk, and Upwork and hereby open-sourced for the benefit of the speech and signal processing community under CC BY-SA 4.0 license (https://github.com/cisco/multilingual-speech-testing/blob/main/LICENSE.txt)
  - 29 files
- Demirsahin, I., et al, "Open-source Multi-speaker Corpora of the English Accents in the British Isles," in Proceedings of The 12th Language Resources and Evaluation Conference (LREC), 2020, pp. 6532–6541. Accessed via Open SLR SLR83 published under CC BY-SA 4.0 license.
  - Corpus: UK/Ireland English dialects (11 files)
  - Resource page: <https://openslr.org/83/>
  - License: <https://openslr.trmal.net/resources/83/LICENSE>
  - Paper: <https://www.aclweb.org/anthology/2020.lrec-1.804>
- SoundCloud under appropriate license (any files used were marked with CC BY 3.0 or CC BY-SA 3.0 license)
  - 16 files from 15 tracks:
    - "70 Sex and the City: The Return (Part 1)", CC BY 3.0, 1 file
      - Creator: Imaginary Advice
      - <https://soundcloud.com/ross-sutherland/70-sex-and-the-city-the-return-part-1>
      - Link verified: 2026-11-23
    - "Back In Session", CC BY 3.0, 1 file
      - Creator: With Good Reason
      - <https://soundcloud.com/withgoodreason/back-in-session>
      - Link verified: 2026-11-23
    - "Girlhood", CC BY 3.0, 1 file
      - Creator: With Good Reason
      - <https://soundcloud.com/withgoodreason/girlhood>
      - Link verified: 2026-11-23
    - "Josh Hart - Top Fuel Winner - DeWalt NHRA Carolina Nationals", CC BY 3.0, 1 file
      - Creator: WFO Radio Podcast
      - <https://soundcloud.com/wforadio/josh-hart-top-fuel-winner-dewalt-nhra-carolina-nationals>
      - Link verified: 2026-11-23
    - "Kickstart Season 3", CC BY-SA 3.0, 1 file
      - Creator: ACMEScience
      - <https://soundcloud.com/acmescience/kickstart-season-3>
      - Link verified: 2026-11-23
    - "Kiwi Farms, Cloudflare, And Infrastructure Content Moderation", CC BY 3.0, 1 file
      - Creator: Techdirt
      - <https://soundcloud.com/techdirt/kiwi-farms-cloudflare-and-infrastructure-content-moderation>
      - Link verified: 2026-11-23
    - "Leah Pruett - Top Fuel Winner - Lucas Oil Winternationals", CC BY 3.0, 1 file
      - Creator: WFO Radio Podcast
      - <https://soundcloud.com/wforadio/leah-pruett-top-fuel-winner-lucas-oil-winternationals>
      - Link verified: 2026-11-23
    - "Making Home", CC BY 3.0, 1 file
      - Creator: With Good Reason
      - <https://soundcloud.com/withgoodreason/making-home>
      - Link verified: 2026-11-23
    - "Policing The Jig", CC BY 3.0, 1 file
      - Creator: With Good Reason
      - <https://soundcloud.com/withgoodreason/policing-the-jig>
      - Link verified: 2026-11-23
    - "REPLAY Talkin Hurricanes", CC BY 3.0, 1 file
      - Creator: With Good Reason
      - <https://soundcloud.com/withgoodreason/replay-talkin-hurricanes-hour>
      - Link verified: 2026-11-23
    - "REPLAY The Voyage of the USS Albatross", CC BY 3.0, 2 files
      - Creator: With Good Reason
      - <https://soundcloud.com/withgoodreason/replay-the-voyage-of-the-uss-albatross>
      - Link verified: 2026-11-23
    - "Sucky Strategy Sucks: Thoughts From Maharrey Head 139", CC BY 3.0, 1 file
      - Creator: Michael Maharrey
      - <https://soundcloud.com/michael-maharrey/sucky-strategy-sucks-thoughts-from-maharrey-head-139>
      - Link verified: 2026-11-23
    - "There Are Both Smart & Dumb Ways To Improve Copyright", CC BY 3.0, 1 file
      - Creator: Techdirt
      - <https://soundcloud.com/techdirt/there-are-both-smart-dumb-ways-to-improve-copyright>
      - Link verified: 2026-11-23
    - "UFOs And Space Aliens", CC BY 3.0, 1 file
      - Creator: With Good Reason
      - <https://soundcloud.com/withgoodreason/ufos-and-space-aliens>
      - Link verified: 2026-11-23
    - "Why do you have to come to Iowa if you want to be president?", CC BY-SA 3.0, 1 file
      - Creator: CQ Roll Call Podcast
      - <https://soundcloud.com/cq-rollcall/from-political-theater-iowa-state-fair-why-do-you-have-to-come-here-to-be-president>
      - Link verified: 2026-11-23
- Wikimedia audio resources under appropriate license (any files used were marked with CC BY-SA license; versions used: 2.0, 3.0 US, 4.0)
  - 4 files from 3 recordings:
    - "Bad Voltage 3x05- This Podcast Will Self Destruct (IA bad-voltage-3x05)", CC BY-SA 2.0, 1 file
      - Creator: Stuart Langridge, Jono Bacon, Jeremy Garcia
      - <https://commons.wikimedia.org/wiki/File:Bad_Voltage_3x05-_This_Podcast_Will_Self_Destruct_(IA_bad-voltage-3x05).mp3>
      - Link verified: 2026-11-23
    - "Communia and the quest to save public domain (IA communiaandpublicdomain)", CC BY-SA 4.0, 2 files
      - Creator: White Market Podcast
      - <https://commons.wikimedia.org/wiki/File:Communia_and_the_quest_to_save_public_domain_(IA_communiaandpublicdomain).mp3>
      - Link verified: 2026-11-23
    - "TCLP 2011-11-20 News (IA Tclp2011-11-20News)", CC BY-SA 3.0 US, 1 file
      - Creator: Thomas Gideon
      - <https://commons.wikimedia.org/wiki/File:TCLP_2011-11-20_News_(IA_Tclp2011-11-20News).mp3>
      - Link verified: 2026-11-23

### clean_spa

Audio: `clean_spa/` (30 files). Metadata: [`clean_spa/meta.csv`](clean_spa/meta.csv)

#### Data sources

- Original audio data collected by Cisco Systems via crowdsourcing on Prolific, Amazon Mechanical Turk, and Upwork and hereby open-sourced for the benefit of the speech and signal processing community under CC BY-SA 4.0 license (https://github.com/cisco/multilingual-speech-testing/blob/main/LICENSE.txt)
  - 9 files
- Guevara-Rukoz, A., et al, "Crowdsourcing Latin American Spanish for Low-Resource Text-to-Speech," in Proceedings of The 12th Language Resources and Evaluation Conference (LREC), 2020, pp. 6504–6513. Accessed via Open SLR SLR71 published under CC BY-SA 4.0 license.
  - Corpus: Chilean Spanish (4 files)
  - Resource page: <https://openslr.org/71/>
  - License: <https://openslr.trmal.net/resources/71/LICENSE>
  - Paper: <https://www.aclweb.org/anthology/2020.lrec-1.801>
- Guevara-Rukoz, A., et al, "Crowdsourcing Latin American Spanish for Low-Resource Text-to-Speech," in Proceedings of The 12th Language Resources and Evaluation Conference (LREC), 2020, pp. 6504–6513. Accessed via Open SLR SLR72 published under CC BY-SA 4.0 license.
  - Corpus: Colombian Spanish (4 files)
  - Resource page: <https://openslr.org/72/>
  - License: <https://openslr.trmal.net/resources/72/LICENSE>
  - Paper: <https://www.aclweb.org/anthology/2020.lrec-1.801>
- Guevara-Rukoz, A., et al, "Crowdsourcing Latin American Spanish for Low-Resource Text-to-Speech," in Proceedings of The 12th Language Resources and Evaluation Conference (LREC), 2020, pp. 6504–6513. Accessed via Open SLR SLR73 published under CC BY-SA 4.0 license.
  - Corpus: Peruvian Spanish (5 files)
  - Resource page: <https://openslr.org/73/>
  - License: <https://openslr.trmal.net/resources/73/LICENSE>
  - Paper: <https://www.aclweb.org/anthology/2020.lrec-1.801>
- Guevara-Rukoz, A., et al, "Crowdsourcing Latin American Spanish for Low-Resource Text-to-Speech," in Proceedings of The 12th Language Resources and Evaluation Conference (LREC), 2020, pp. 6504–6513. Accessed via Open SLR SLR74 published under CC BY-SA 4.0 license.
  - Corpus: Puerto Rican Spanish (1 file)
  - Resource page: <https://openslr.org/74/>
  - License: <https://openslr.trmal.net/resources/74/LICENSE>
  - Paper: <https://www.aclweb.org/anthology/2020.lrec-1.801>
- Guevara-Rukoz, A., et al, "Crowdsourcing Latin American Spanish for Low-Resource Text-to-Speech," in Proceedings of The 12th Language Resources and Evaluation Conference (LREC), 2020, pp. 6504–6513. Accessed via Open SLR SLR75 published under CC BY-SA 4.0 license.
  - Corpus: Venezuelan Spanish (7 files)
  - Resource page: <https://openslr.org/75/>
  - License: <https://openslr.trmal.net/resources/75/LICENSE>
  - Paper: <https://www.aclweb.org/anthology/2020.lrec-1.801>

### realworld_eng

Audio: `realworld_eng/` (90 files). Metadata: [`realworld_eng/meta.csv`](realworld_eng/meta.csv)

#### Data sources

- Original audio data collected by Cisco Systems via crowdsourcing on Prolific, Amazon Mechanical Turk, and Upwork and hereby open-sourced for the benefit of the speech and signal processing community under CC BY-SA 4.0 license (https://github.com/cisco/multilingual-speech-testing/blob/main/LICENSE.txt)
  - 90 files

### simultaneous_talkers_eng

Audio: `simultaneous_talkers_eng/` (20 files). Metadata: [`simultaneous_talkers_eng/meta.csv`](simultaneous_talkers_eng/meta.csv)

#### Data sources

- Original audio data collected by Cisco Systems via crowdsourcing on Prolific, Amazon Mechanical Turk, and Upwork and hereby open-sourced for the benefit of the speech and signal processing community under CC BY-SA 4.0 license (https://github.com/cisco/multilingual-speech-testing/blob/main/LICENSE.txt)
  - 20 files

### drt_eng

Audio: `drt_eng/` (380 files). Metadata: [`drt_eng/meta.csv`](drt_eng/meta.csv)

#### Data sources

- L. Lechler, K. Wojcicki, "Crowdsourced Multilingual Speech Intelligibility Testing," in ICASSP, 2024, pp. 1441-1445. The Diagnostic Rhyme Test data in this test set is a subset of the English data set previously released in this repository but at a sampling rate of 24 kHz. This data is licensed under CC BY-SA 4.0 license (https://github.com/cisco/multilingual-speech-testing/blob/main/LICENSE.txt).

### drt_spa

Audio: `drt_spa/` (212 files). Metadata: [`drt_spa/meta.csv`](drt_spa/meta.csv)

#### Data sources

- L. Lechler, K. Wojcicki, "Crowdsourced Multilingual Speech Intelligibility Testing," in ICASSP, 2024, pp. 1441-1445. The Diagnostic Rhyme Test data in this test set is a subset of the Spanish data set previously released in this repository but at a sampling rate of 24 kHz. This data is licensed under CC BY-SA 4.0 license (https://github.com/cisco/multilingual-speech-testing/blob/main/LICENSE.txt).

### drt_cmn

Audio: `drt_cmn/` (383 files). Metadata: [`drt_cmn/meta.csv`](drt_cmn/meta.csv)

#### Data sources

- L. Lechler, K. Wojcicki, "Crowdsourced Multilingual Speech Intelligibility Testing," in ICASSP, 2024, pp. 1441-1445. The Diagnostic Rhyme Test data in this test set is a subset of the Chinese data set previously released in this repository but at a sampling rate of 24 kHz. This data is licensed under CC BY-SA 4.0 license (https://github.com/cisco/multilingual-speech-testing/blob/main/LICENSE.txt).

### drt_cmn_tone

Audio: `drt_cmn_tone/` (160 files). Metadata: [`drt_cmn_tone/meta.csv`](drt_cmn_tone/meta.csv)

#### Data sources

- L. Lechler, K. Wojcicki, "Crowdsourced Multilingual Speech Intelligibility Testing," in ICASSP, 2024, pp. 1441-1445. The Diagnostic Rhyme Test data in this test set is a subset of the Chinese tone data set previously released in this repository but at a sampling rate of 24 kHz. This data is licensed under CC BY-SA 4.0 license (https://github.com/cisco/multilingual-speech-testing/blob/main/LICENSE.txt).


## Note on the use of this data

All test data of the blind test sets is suitable for the purpose of evaluating codecs and possibly other speech processing applications in human listening tests beyond the scope of this challenge. 

The source licenses for the blind test set audio data are suitable for research and development as well as commercial use (subject to further obligations of attribution and share-alike responsibilities in most cases). Please see individual CSV files with metadata for file-specific source and license information. 

The majority of the audio data is original audio data collected by Cisco Systems and hereby open-sourced for the benefit of the speech and signal processing community under [CC BY-SA 4.0 license](https://creativecommons.org/licenses/by-sa/4.0/). Other sources of data are listed above with the respective general license for each data set. File-specific license information can be found in the meta.csv files inside the subset folders. 

Any files may have been modified from the original in terms of the duration of the audio file (cropping) as well as level rescaling. Additional metadata may have been provided that may not stem from the original source but was either labelled by human annotators or generated using [OpenAI's Whisper](https://github.com/openai/whisper), open-sourced under [MIT license](https://github.com/openai/whisper/blob/main/LICENSE) for ASR, language identification, accent identification, and speaker gender prediction, if not available at the source.
