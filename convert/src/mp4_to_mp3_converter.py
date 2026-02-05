"""
MP4 to MP3 Converter
Windows 11 환경에서 지정된 디렉터리의 모든 MP4 파일을 MP3로 변환합니다.
"""

import os
from pathlib import Path
from moviepy.editor import VideoFileClip


def convert_mp4_to_mp3(input_dir):
    """
    지정된 디렉터리의 모든 MP4 파일을 MP3로 변환
    
    Args:
        input_dir (str): MP4 파일이 있는 디렉터리 경로
    """
    # 입력 디렉터리 확인
    input_path = Path(input_dir)
    if not input_path.exists():
        print(f"❌ 디렉터리를 찾을 수 없습니다: {input_dir}")
        return
    
    if not input_path.is_dir():
        print(f"❌ 올바른 디렉터리가 아닙니다: {input_dir}")
        return
    
    # convert 폴더 생성
    output_dir = input_path / "convert"
    output_dir.mkdir(exist_ok=True)
    print(f"✅ 출력 폴더: {output_dir}")
    
    # MP4 파일 검색
    mp4_files = list(input_path.glob("*.mp4")) + list(input_path.glob("*.MP4"))
    
    if not mp4_files:
        print(f"⚠️  MP4 파일을 찾을 수 없습니다: {input_dir}")
        return
    
    print(f"\n📁 총 {len(mp4_files)}개의 MP4 파일을 찾았습니다.\n")
    
    # 변환 작업
    success_count = 0
    fail_count = 0
    
    for idx, mp4_file in enumerate(mp4_files, 1):
        try:
            print(f"[{idx}/{len(mp4_files)}] 변환 중: {mp4_file.name}")
            
            # 출력 파일명 생성
            output_file = output_dir / f"{mp4_file.stem}.mp3"
            
            # 이미 변환된 파일이 있으면 건너뛰기
            if output_file.exists():
                print(f"  ⏭️  이미 존재함 (건너뜀): {output_file.name}")
                continue
            
            # 비디오 파일 로드
            video = VideoFileClip(str(mp4_file))
            
            # MP3로 변환 (일반 품질: 128kbps)
            video.audio.write_audiofile(
                str(output_file),
                bitrate="128k",
                verbose=False,
                logger=None
            )
            
            # 리소스 해제
            video.close()
            
            print(f"  ✅ 완료: {output_file.name}\n")
            success_count += 1
            
        except Exception as e:
            print(f"  ❌ 오류 발생: {mp4_file.name}")
            print(f"     {str(e)}\n")
            fail_count += 1
    
    # 결과 요약
    print("=" * 50)
    print(f"🎉 변환 완료!")
    print(f"   성공: {success_count}개")
    if fail_count > 0:
        print(f"   실패: {fail_count}개")
    print(f"   저장 위치: {output_dir}")
    print("=" * 50)


def main():
    """메인 함수"""
    print("=" * 50)
    print("MP4 to MP3 변환기")
    print("=" * 50)
    
    # 사용자로부터 디렉터리 입력받기
    while True:
        input_dir = input("\nMP4 파일이 있는 디렉터리 경로를 입력하세요: ").strip()
        
        # 따옴표 제거 (드래그 앤 드롭 시 추가될 수 있음)
        input_dir = input_dir.strip('"').strip("'")
        
        if input_dir.lower() == 'q':
            print("프로그램을 종료합니다.")
            return
        
        if input_dir:
            break
        else:
            print("⚠️  경로를 입력해주세요. (종료하려면 'q' 입력)")
    
    print()
    convert_mp4_to_mp3(input_dir)
    
    input("\n완료! 엔터를 눌러 종료하세요...")


if __name__ == "__main__":
    main()
