#!/usr/bin/env bash
# Download all publicly-accessible PDFs for the CPS literature pool into references/library/
# Paywalled / member-only items are skipped and logged to DOWNLOAD_STATUS.md
set -u

LIB="/Users/benjaminzth/Desktop/Courses/CPS_Project/references/library"
LOG="/Users/benjaminzth/Desktop/Courses/CPS_Project/references/_tmp/download.log"
mkdir -p "$LIB"
mkdir -p "$(dirname "$LOG")"
: > "$LOG"

UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 13_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"

fetch() {
  local id="$1"; local url="$2"; local out="$LIB/$3"
  echo "==> $id  $url" | tee -a "$LOG"
  if [[ -s "$out" ]]; then
    echo "    [skip] already exists ($(stat -f%z "$out") bytes)" | tee -a "$LOG"
    return 0
  fi
  if curl --fail --location --silent --show-error \
       --user-agent "$UA" \
       --max-time 90 \
       --retry 2 --retry-delay 2 \
       -o "$out" "$url"; then
    local size; size=$(stat -f%z "$out" 2>/dev/null || echo 0)
    if [[ "$size" -lt 5000 ]]; then
      echo "    [warn] file too small ($size bytes) -- check manually" | tee -a "$LOG"
      mv "$out" "$out.suspect"
      return 1
    fi
    echo "    [ok]   $size bytes" | tee -a "$LOG"
    return 0
  else
    echo "    [fail] curl exit $?" | tee -a "$LOG"
    rm -f "$out"
    return 1
  fi
}

# ============================================================
# L1 — Standards & Regulation (R01-R13)
# ============================================================
# R01-R06: SAE / ISO / UL — paywalled; skip (log in DOWNLOAD_STATUS)
# R07 UNECE R157 (consolidated 01 series amendments)
fetch R07 \
  "https://unece.org/sites/default/files/2022-05/ECE-TRANS-WP.29-2022-59r1e.pdf" \
  "R07_UNECE_R157_ALKS_01_amendments_2022.pdf"

# R08 NHTSA ADS 2.0
fetch R08 \
  "https://www.nhtsa.gov/sites/nhtsa.dot.gov/files/documents/13069a-ads2.0_090617_v9a_tag.pdf" \
  "R08_NHTSA_ADS_2.0_2017.pdf"

# R09 NHTSA AV STEP NPRM (Federal Register PDF)
fetch R09 \
  "https://www.govinfo.gov/content/pkg/FR-2025-01-15/pdf/2024-30854.pdf" \
  "R09_NHTSA_AV_STEP_NPRM_2025.pdf"

# R10 NHTSA Standing General Order 2021-01 (amended, current PDF on nhtsa.gov)
fetch R10 \
  "https://www.nhtsa.gov/sites/nhtsa.gov/files/2023-04/Third-Amended-SGO-2021-01_2023-04-05_2.pdf" \
  "R10_NHTSA_SGO_2021-01_amended_2023.pdf"

# R11 California DMV Article 3.7 modified text (2025-04-15)
fetch R11 \
  "https://www.dmv.ca.gov/portal/file/modified-regulatory-text-article-3-7-2025-0415-04-pdf/" \
  "R11_CA_DMV_Art_3.7_modified_2025.pdf"

# R12 UK Automated Vehicles Act 2024 (official PDF)
fetch R12 \
  "https://www.legislation.gov.uk/ukpga/2024/10/pdfs/ukpga_20240010_en.pdf" \
  "R12_UK_Automated_Vehicles_Act_2024.pdf"

# R13 UK Law Commission Remote Driving Advice (Feb 2023, official summary + full)
fetch R13a \
  "https://cloud-platform-e218f50a4812967ba1215eaecede923f.s3.amazonaws.com/uploads/sites/30/2023/02/RD-Advice-paper-for-20-02-23.pdf" \
  "R13_UK_LawCom_Remote_Driving_Advice_2023.pdf"
# fallback mirror
if [[ ! -s "$LIB/R13_UK_LawCom_Remote_Driving_Advice_2023.pdf" ]]; then
  fetch R13b \
    "https://www.britishmotorcyclists.co.uk/wp-content/uploads/2023/02/RD-Advice-paper-for-20-02-23.pdf" \
    "R13_UK_LawCom_Remote_Driving_Advice_2023.pdf"
fi

# ============================================================
# L2 — Human Factors (R14-R25) — mostly paywalled; only attempt open-access mirrors
# ============================================================
# R18 Merat 2014 — White Rose eprints open access
fetch R18 \
  "https://eprints.whiterose.ac.uk/84460/8/MERATetal_TransitiontoManual.pdf" \
  "R18_Merat_2014_TransitionToManual.pdf"

# R23 Pipkorn 2022 — PMC open access (PubMed Central)
fetch R23 \
  "https://pmc.ncbi.nlm.nih.gov/articles/PMC10757385/pdf/10.1177_00187208221093863.pdf" \
  "R23_Pipkorn_2022_OnRoad_TOR_VisualAttention.pdf"

# ============================================================
# L3 — Law / Ethics / Investigation (R26-R37)
# ============================================================
# R26 Santoni de Sio & van den Hoven 2018 — Frontiers OA
fetch R26 \
  "https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2018.00015/pdf" \
  "R26_SantoniDeSio_vandenHoven_2018_MHC.pdf"

# R29 NTSB Tempe Uber HAR-19/03
fetch R29 \
  "https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf" \
  "R29_NTSB_Tempe_Uber_HAR1903.pdf"

# R30 NTSB Mountain View Tesla HAR-20/01
fetch R30 \
  "https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR2001.pdf" \
  "R30_NTSB_MountainView_Tesla_HAR2001.pdf"

# R31 NTSB Delray Beach Tesla HAB-20/01
fetch R31 \
  "https://data.ntsb.gov/Docket/Document/docBLOB?FileExtension=pdf&FileName=HAB2001-Rel.pdf&ID=9288075" \
  "R31_NTSB_DelrayBeach_Tesla_HAB2001.pdf"

# R32 NHTSA Tesla Recall 23V-085 official document
fetch R32 \
  "https://static.nhtsa.gov/odi/rcl/2023/RCLRPT-23V085-2358.PDF" \
  "R32_NHTSA_Tesla_FSD_Recall_23V085.pdf"

# R37 UK Law Commission 2022 Automated Vehicles joint report
fetch R37 \
  "https://cloud-platform-e218f50a4812967ba1215eaecede923f.s3.amazonaws.com/uploads/sites/30/2022/01/AV-final-report.pdf" \
  "R37_UK_LawCom_AV_JointReport_2022.pdf"
if [[ ! -s "$LIB/R37_UK_LawCom_AV_JointReport_2022.pdf" ]]; then
  # alternative mirror
  fetch R37b \
    "https://s3-eu-west-2.amazonaws.com/lawcom-prod-storage-11jsxou24uy7q/uploads/2022/01/AV-final-report.pdf" \
    "R37_UK_LawCom_AV_JointReport_2022.pdf"
fi

# ============================================================
# L4 — Architecture / Foundation Models / Cybersecurity (R38-R45, R50)
# ============================================================
# R38 RSS — arXiv
fetch R38 \
  "https://arxiv.org/pdf/1708.06374" \
  "R38_ShalevShwartz_2017_RSS_MobilEye.pdf"

# R40 DriveVLM — arXiv
fetch R40 \
  "https://arxiv.org/pdf/2402.12289" \
  "R40_Tian_2024_DriveVLM_CoRL.pdf"

# R41 DriveLM — arXiv
fetch R41 \
  "https://arxiv.org/pdf/2312.14150" \
  "R41_Sima_2024_DriveLM_ECCV.pdf"

# R43 Bogdoll Taxonomy of Teleoperation — arXiv
fetch R43 \
  "https://arxiv.org/pdf/2202.06481" \
  "R43_Bogdoll_2022_TeleopTaxonomy.pdf"

# R44 Kettwich et al. 2021 — MDPI Applied Sciences OA
fetch R44 \
  "https://www.mdpi.com/2076-3417/11/7/3208/pdf" \
  "R44_Kettwich_2021_RemoteOperator_HMI.pdf"

# R50 V2X-VLM — arXiv
fetch R50 \
  "https://arxiv.org/pdf/2408.09251" \
  "R50_You_2024_V2X-VLM.pdf"

# ============================================================
# L5 — AGV / Industrial (R46-R49, R51)
# ============================================================
# R51 Mining trucks review — JKSMER open
fetch R51 \
  "https://www.jksmer.or.kr/articles/pdf/LVrg/jksmer-2025-062-01-09.pdf" \
  "R51_Park_2025_AutonomousMiningTrucks_Review.pdf"

echo
echo "=== Done. Output: $LIB ==="
ls -la "$LIB" | tee -a "$LOG"
