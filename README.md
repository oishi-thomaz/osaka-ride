# osaka-ride

自転車で大阪をめぐる縦型3D動画（9:16・60秒）の3Dデータと書き出しの仕組み。

- `work/` 場面ごとの Blender（bpy）スクリプト。並びは `work/clips.py`
- `osm/` 地図データ
- `rocketbox/` 人物と動き
- `assets/tx/` 質感画像
- `.github/workflows/render.yml` コマを分担して描く仕組み（手動で起動）

## 使っている素材

- 地図・建物：© [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors（ODbL）
- 人物と動き：[Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox)（MIT）
- 質感：[Poly Haven](https://polyhaven.com/)（CC0）

看板や店の名前は架空のもの。
