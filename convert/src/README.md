# MP4 to MP3 변환기

Windows 11 환경에서 Python 3.11을 사용하여 MP4 파일을 MP3로 변환하는 프로그램입니다.

## 📋 주요 기능

- 지정된 디렉터리의 모든 MP4 파일을 자동으로 검색
- 일반 품질(128kbps) MP3로 변환
- 원본 디렉터리 하위에 `convert` 폴더를 생성하여 변환된 파일 저장
- 변환 진행 상황을 실시간으로 표시
- 이미 변환된 파일은 건너뛰기

## 🔧 설치 방법

### 1. Python 설치 확인
```bash
python --version
```
Python 3.11 이상이 설치되어 있어야 합니다.

### 2. 필요한 패키지 설치

명령 프롬프트(CMD) 또는 PowerShell에서 다음 명령어를 실행하세요:

```bash
pip install -r requirements.txt
```

또는 직접 설치:

```bash
pip install moviepy
```

## 🚀 사용 방법

### 방법 1: 직접 실행

1. 명령 프롬프트나 PowerShell을 실행
2. 스크립트가 있는 폴더로 이동
3. 다음 명령어 실행:

```bash
python mp4_to_mp3_converter.py
```

4. MP4 파일이 있는 디렉터리 경로 입력
   - 예시: `C:\Users\YourName\Videos\MyVideos`
   - 또는 폴더를 드래그 앤 드롭하여 경로 입력

### 방법 2: 더블 클릭으로 실행

- `mp4_to_mp3_converter.py` 파일을 더블 클릭하여 실행
- 경로 입력 후 엔터

## 📁 결과

변환된 MP3 파일은 다음 위치에 저장됩니다:

```
원본 디렉터리/
├── video1.mp4
├── video2.mp4
└── convert/          ← 새로 생성됨
    ├── video1.mp3
    └── video2.mp3
```

## ⚙️ 변환 설정

- **비트레이트**: 128kbps (일반 음질)
- **포맷**: MP3
- **파일명**: 원본 MP4 파일명과 동일 (확장자만 .mp3로 변경)

## 💡 팁

1. **대용량 파일**: 큰 비디오 파일은 변환에 시간이 걸립니다
2. **중복 변환 방지**: 이미 변환된 파일이 있으면 자동으로 건너뜁니다
3. **종료**: 디렉터리 입력 시 'q'를 입력하면 프로그램이 종료됩니다

## ⚠️ 문제 해결

### MoviePy 설치 오류
```bash
pip install --upgrade pip
pip install moviepy
```

### ffmpeg 관련 오류
MoviePy는 내부적으로 ffmpeg를 사용합니다. 오류가 발생하면 다음을 시도하세요:

```bash
pip install imageio-ffmpeg
```

### 권한 오류
- 관리자 권한으로 명령 프롬프트 실행
- 또는 다른 디렉터리에서 시도

## 📝 라이선스

자유롭게 사용하세요!
