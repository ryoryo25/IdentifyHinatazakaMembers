import os
import cv2
import numpy as np
from insightface.app import FaceAnalysis
from insightface.app.common import Face
from analyzerbase import AnalyzerBase
from typing import Any

# References:
# InsightFace
# - https://nuco.co.jp/blog/article/TbUHF1lK
# - https://resanaplaza.com/2023/07/17/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E6%BA%80%E8%BC%89%E3%80%91python%E3%81%A7%E9%A1%94%E3%81%AE%E6%A4%9C%E5%87%BA%EF%BC%8F%E8%AA%8D%E8%AD%98%E3%82%92%E3%81%99%E3%82%8B%E3%81%AB%E3%81%AF/
# - https://qiita.com/keisuke-okb/items/de7845dc695e3b432243
class AnalyzerIF(AnalyzerBase):
    COSINE_THRESHOLD = 0.3

    def __init__(self) -> None:
        self.analyzer = FaceAnalysis()
        self.analyzer.prepare(ctx_id=0, det_thresh=0.4) # type: ignore
        self.db: list[tuple[int, np.ndarray[Any, Any]]] = []

    def init_db(self, photo_path: str) -> None:
        print("Initializing database...")
        member_dirs = self._list_members(photo_path)
        for id, photo_paths in member_dirs:
            if len(photo_paths) <= 0:
                continue
            latest_photo_path = photo_paths[-1]
            full_path_no_ext = os.path.splitext(latest_photo_path)[0]
            latest_feature_path = f"{full_path_no_ext}-if.{self.FEATURE_EXT}"

            if os.path.isfile(latest_feature_path):
                feature = np.load(latest_feature_path)
                print(f"load from file: {os.path.basename(latest_feature_path)}")
            else:
                image = cv2.imread(latest_photo_path)
                face: Face = self.analyzer.get(image)[0]
                feature = face.normed_embedding
                np.save(latest_feature_path, feature)
                print(f"analyzed member {id}")

            self.db.append((id, feature))
        print("Initialization done")

    def _cos_sim(self, feature1: np.ndarray, feature2: np.ndarray) -> float:
        return feature1 @ feature2

    def _matched_member_id(self, target_face: Face):
        max_cos_sim = -1000000
        found_id = -1
        for id, feature in self.db:
            sim = self._cos_sim(target_face.normed_embedding, feature)
            if sim > max_cos_sim:
                max_cos_sim = sim
                found_id = id
        print(max_cos_sim)
        if max_cos_sim >= self.COSINE_THRESHOLD:
            return found_id
        return -1

    def locate_members(self, photo_path: str) -> list[tuple[int, Face]]:
        result_list: list[tuple[int, Face]] = []

        print("analyzing photo...")
        image = cv2.imread(photo_path)
        faces: list[Face] = self.analyzer.get(image)
        for face in faces:
            id = self._matched_member_id(face)
            if id >= 0:
                result_list.append((id, face))
        print("analyzing done")
        return result_list
