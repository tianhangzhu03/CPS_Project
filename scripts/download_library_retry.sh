#!/usr/bin/env bash
set -u
LIB="/Users/benjaminzth/Desktop/Courses/CPS_Project/references/library"
LOG="/Users/benjaminzth/Desktop/Courses/CPS_Project/references/_tmp/download_retry.log"
: > "$LOG"

UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 13_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"

fetch() {
  local id="$1"; local url="$2"; local out="$LIB/$3"; local referer="${4:-}"
  echo "==> $id  $url" | tee -a "$LOG"
  if [[ -s "$out" ]]; then
    echo "    [skip] already exists" | tee -a "$LOG"; return 0
  fi
  local headers=( -H "User-Agent: $UA"
                  -H "Accept: application/pdf,application/octet-stream,*/*"
                  -H "Accept-Language: en-US,en;q=0.9" )
  if [[ -n "$referer" ]]; then
    headers+=( -H "Referer: $referer" )
  fi
  if curl --fail --location --silent --show-error \
       "${headers[@]}" \
       --max-time 120 --retry 2 --retry-delay 3 \
       -o "$out" "$url"; then
    local size; size=$(stat -f%z "$out" 2>/dev/null || echo 0)
    if [[ "$size" -lt 5000 ]]; then
      echo "    [warn] too small ($size B), keep as .suspect" | tee -a "$LOG"
      mv "$out" "$out.suspect"; return 1
    fi
    echo "    [ok]   $size B" | tee -a "$LOG"; return 0
  fi
  echo "    [fail] curl exit $?" | tee -a "$LOG"; rm -f "$out"; return 1
}

# --- R07 UNECE R157 (newer consolidated R157e.pdf path) ---
fetch R07 \
  "https://unece.org/sites/default/files/2023-12/R157e.pdf" \
  "R07_UNECE_R157_ALKS_consolidated_2023.pdf" \
  "https://unece.org/transport/documents/2021/03/standards/un-regulation-no-157-automated-lane-keeping-systems-alks"

# --- R08 NHTSA ADS 2.0 via TRID/transportation.gov backups (NHTSA direct usually 403) ---
# Try Federal Register PDF version then DOT mirror
fetch R08 \
  "https://www.federalregister.gov/documents/full_text/pdf/2017/09/15/2017-19637.pdf" \
  "R08_NHTSA_ADS_2.0_2017.pdf" \
  "https://www.nhtsa.gov/"

# --- R10 NHTSA SGO 2021-01 (jdsupra mirror) ---
fetch R10a \
  "https://www.jdsupra.com/post/fileServer.aspx?fName=33b0ab1c-6ede-46f4-b285-73a3fbb42945.pdf" \
  "R10_NHTSA_SGO_2021-01_jdsupra_mirror.pdf"

# --- R18 Merat 2014 (White Rose eprints, correct path) ---
fetch R18 \
  "https://eprints.whiterose.ac.uk/id/eprint/84460/7/1-s2.0-S1369847814001284-main.pdf" \
  "R18_Merat_2014_TransitionToManual.pdf" \
  "https://eprints.whiterose.ac.uk/84460/"

# --- R23 Pipkorn 2022 (try alternative PMC URL formats) ---
fetch R23 \
  "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10757385/pdf/10.1177_00187208221093863.pdf" \
  "R23_Pipkorn_2022_OnRoad_TOR_VisualAttention.pdf" \
  "https://pmc.ncbi.nlm.nih.gov/articles/PMC10757385/"

# --- R32 NHTSA Tesla Recall 23V-085 (correct file ID -9893) ---
fetch R32 \
  "https://static.nhtsa.gov/odi/rcl/2023/RCLRPT-23V085-9893.PDF" \
  "R32_NHTSA_Tesla_FSD_Recall_23V085.pdf" \
  "https://www.nhtsa.gov/recalls"

# --- R37 UK LawCom 2022 Joint Report (justice.gov.uk CDN) ---
fetch R37 \
  "https://cdn.websitebuilder.service.justice.gov.uk/uploads/sites/54/2025/12/Automated-vehicles-joint-report-cvr-03-02-22.pdf" \
  "R37_UK_LawCom_AV_JointReport_2022.pdf" \
  "https://lawcom.gov.uk/project/automated-vehicles/"

# --- R44 Kettwich 2022 "A Helping Human Hand" (Appl. Sci. 12(9):4350, OA) ---
fetch R44 \
  "https://www.mdpi.com/2076-3417/12/9/4350/pdf" \
  "R44_Kettwich_2022_HelpingHumanHand_RemoteOp.pdf" \
  "https://www.mdpi.com/2076-3417/12/9/4350"

echo
echo "=== Retry done ==="
ls -la "$LIB" | tee -a "$LOG"
