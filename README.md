# cad2bim-task002

<p align="center">
  <a href="https://awesome639.github.io/repos.html"><img src="https://img.shields.io/badge/Repo%20map-13%20public-3D6BFF?style=flat-square" alt="Repo map"></a>
  <a href="https://awesome639.github.io/"><img src="https://img.shields.io/badge/Site-awesome639.github.io-12D6C4?style=flat-square" alt="Site"></a>
  <a href="https://github.com/AWEsome639"><img src="https://img.shields.io/badge/Profile-AWEsome639-2C5BFF?style=flat-square" alt="Profile"></a>
</p>

<p align="center">
  <img src="https://aka.doubaocdn.com/s/p6CyM8mGBB" width="100%" alt="分层悬浮的冷蓝点云，其中一层局部泛绿光">
</p>

CAD → IFC 任务 002 的数据与评分快照：输入图纸、参考占用点云，
以及和其它同类任务共享的几何公平性工具和评分脚本。
这是任务工作区快照，不是稳定发布的工具。

## 文件清单

| 文件 | 说明 |
| --- | --- |
| `structure002.dxf` | 任务 002 的输入图纸（约 28 MB） |
| `clouds002.npz` | 参考模型八类语义（梁/板/柱/墙/门/窗/楼梯/栏杆）占用点云（约 57 MB） |
| `apertures002.npz` | 门窗洞口归一化数据，评分时与参考点云配套使用 |
| `fairness002.py` | 八类 CAD-to-IFC 任务共享的几何等价/开洞归一化工具（依赖 numpy、scipy） |
| `fairness.py` | 转发垫片：把 `fairness002` 的公开接口以通用名暴露给评分脚本 |
| `tests/test_fairness.py` | 冒烟测试：垫片接线、合成行为与 apertures 回退 |
| `score002.py` | 评分器：语义占用点云的对称覆盖 F1，无实例匹配；也可提取参考点云/准备洞口数据 |

## 运行评分

评分脚本按通用命名引用同目录文件；本仓已用 `fairness.py` 转发垫片
和 apertures 文件名回退（`apertures.npz` 优先、`apertures*.npz` 回退）
对齐命名，无需再做改名副本：

```bash
pip install -r requirements.txt
python3 tests/test_fairness.py   # 可选：冒烟测试

python3 score002.py --submission model.ifc --reference clouds002.npz --out out/
# 结果：out/reward.json（总分）与 out/score_details.json（明细）
```

其它模式（见 `score002.py` 的 `main()`）：

```bash
# 从参考 IFC 提取占用点云到 --reference 路径
python3 score002.py --extract reference.ifc --reference clouds002.npz
# 为参考模型准备洞口数据（写到参考点云同目录的 apertures.npz）
python3 score002.py --prepare-apertures reference.ifc --reference clouds002.npz
```

评分时还会在参考点云同目录查找可选文件：`grid-origin.json`、
`guard-zones.json`、`optional-volumes.npz`、`drawing-alternatives.npz`，
不存在则按默认处理。

## 为什么不计实例匹配

评分只看语义占用点云的对称覆盖 F1：八类构件各算各的覆盖，重建出体量即算命中，
不要求某根梁和参考里的某根梁对上号，也不看编号、拆分顺序和族名。

这是刻意的取舍。同一张图纸可以有好几种都合规的建模方式，计实例匹配等于给其中一种
写法打分、不给另一种；只算覆盖，所有合规写法一视同仁。代价也在：**细碎构件容易占便宜**——
将体量拆成很多小块，覆盖面积的收益不降反升。所以这份分数适合横向比同一类模型，
不适合当成绝对质量。

<p align="center">
  <img src="https://aka.doubaocdn.com/s/kZnWitef4a" width="100%" alt="两片悬浮的极薄玻璃方片：下方一片刻满极细交叉线痕如展开的图纸，上方一片由细碎光点稀疏铺成，两片之间一道极细电蓝横线，右侧光点透出薄荷绿">
</p>

<p align="center"><i>两片只对体量、不对编号。外链为 30 天签票，到期需替换。</i></p>

## 数据体积说明

本仓二进制数据合计约 85 MB，直接存放在 Git 历史中，克隆较慢。
后续若继续新增任务数据，建议迁移到 Git LFS 或 Release 附件，
并只在仓库里保留代码与说明；迁移涉及历史处理，需要仓库主人确认后再做。

## 许可证

MIT — 见 [LICENSE](LICENSE)。
