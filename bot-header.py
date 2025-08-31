import sys
import analyzerif
from constants import ARTIST_PHOTO_PATH

def main():
    if len(sys.argv) != 2:
        print("Usage: python bot-header.py <photo_path1>")
        sys.exit(1)

    analyzer = analyzerif.AnalyzerIF()
    analyzer.init_db(ARTIST_PHOTO_PATH) # type: ignore

    photo_path = sys.argv[1]

    create_header_photo(photo_path, analyzer)

def create_header_photo(photo_path: str, analyzer: analyzerif.AnalyzerIF) -> None:
    faces = analyzer.locate_members(photo_path)
    print(faces)

if __name__ == "__main__":
    main()