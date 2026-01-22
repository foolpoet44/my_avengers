import pandas as pd
import os
import glob
from datetime import datetime

# ==========================================
# 🍱 [AX Snack Bar] 밀키트 1호: 엑셀 병합기
# "흩어진 엑셀 파일들, 1초 만에 하나로 합쳐드립니다."
# ==========================================

def merge_excel_files(target_folder, output_filename="merged_result.xlsx"):
    """
    지정된 폴더에 있는 모든 엑셀(.xlsx) 파일을 찾아 하나로 합칩니다.
    """
    
    # 1. 엑셀 파일 찾기 (재료 준비)
    print(f"📂 '{target_folder}' 폴더에서 엑셀 파일을 찾고 있습니다...")
    
    # glob: 폴더 내의 특정 패턴 파일을 모두 찾아주는 도구입니다.
    # *.xlsx: 이름은 상관없고 확장자가 xlsx인 모든 파일
    all_files = glob.glob(os.path.join(target_folder, "*.xlsx"))
    
    # 병합된 결과 파일이 이미 있다면 리스트에서 제외 (무한루프 방지)
    all_files = [f for f in all_files if output_filename not in f]
    
    if not all_files:
        print("❌ 엑셀 파일을 찾을 수 없습니다! 폴더 경로를 확인해주세요.")
        return

    print(f"🍳 총 {len(all_files)}개의 파일을 발견했습니다. 요리(병합)를 시작합니다!")

    # 2. 파일 하나씩 읽어서 리스트에 담기 (재료 손질)
    merged_data = []
    
    for file in all_files:
        try:
            # 엑셀 읽기
            df = pd.read_excel(file)
            
            # (옵션) 데이터가 어느 파일에서 왔는지 표시해주면 나중에 편합니다.
            df['Source_File'] = os.path.basename(file)
            
            merged_data.append(df)
            print(f"  ✅ 읽기 성공: {os.path.basename(file)}")
            
        except Exception as e:
            print(f"  ⚠️ 읽기 실패: {os.path.basename(file)} - {e}")

    # 3. 데이터 합치기 (조리)
    if merged_data:
        print("🔥 데이터를 하나로 뭉치는 중...")
        final_df = pd.concat(merged_data, ignore_index=True)
        
        # 4. 결과 저장하기 (플레이팅)
        output_path = os.path.join(target_folder, output_filename)
        final_df.to_excel(output_path, index=False)
        
        print("\n" + "="*40)
        print(f"✨ 완성! 모든 데이터가 하나로 합쳐졌습니다.")
        print(f"💾 저장 위치: {output_path}")
        print(f"📊 총 데이터 행(Row) 수: {len(final_df)}개")
        print("="*40)
    else:
        print("❌ 합칠 데이터가 없습니다.")

# ==========================================
# 🚀 실행부 (여기서부터 시작합니다)
# ==========================================
if __name__ == "__main__":
    # 1. 합치고 싶은 엑셀 파일들이 있는 폴더 경로를 입력하세요.
    # (팁: 폴더를 터미널로 드래그하면 경로가 자동으로 입력됩니다!)
    target_dir = input("📂 엑셀 파일들이 있는 폴더 경로를 입력해주세요: ").strip()
    
    # 따옴표 제거 (터미널 입력 시 생길 수 있는 오류 방지)
    target_dir = target_dir.replace("'", "").replace('"', "")
    
    if os.path.isdir(target_dir):
        # 오늘 날짜를 파일명에 붙여줍니다. (예: merged_20240121.xlsx)
        today = datetime.now().strftime("%Y%m%d")
        output_name = f"merged_data_{today}.xlsx"
        
        merge_excel_files(target_dir, output_name)
    else:
        print("❌ 올바른 폴더 경로가 아닙니다. 다시 확인해주세요.")
