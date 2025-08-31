import os
import glob

class AnalyzerBase:
    PHOTO_EXT = "jpg"
    FEATURE_EXT = "npy"

    def init_db(self, photo_path: str) -> None:
        raise RuntimeError("Override this method!")

    def find_members(self, photo_paths: list[str]) -> tuple[set[int], list[set[int]]]:
        raise RuntimeError("Override this method!")

    def _list_members(self, photo_path: str):
        member_dirs = sorted(os.listdir(photo_path))
        for member_dir in member_dirs:
            dir_name = f"{photo_path}/{member_dir}"
            id = int(member_dir[:member_dir.find("-")])
            photo_paths = sorted(glob.glob(f"{dir_name}/*.{self.PHOTO_EXT}"))
            yield (id, photo_paths)
