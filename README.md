# pairwise-camera-zoom-focus

## 领域

应用开发

## 主题

相机变焦与对焦

## 说明

变焦按平滑插值、对焦按触点坐标、录像按连续变焦。

## 目录

- `mobile/__init__.py`
- `mobile/camzoom.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_camzoom.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
