# newwo-wiki

NewWo 对外产品 Wiki。**本仓库为公开仓库，任何内容都会被外部看到。**

## 用途

- GitHub Wiki 的源文件（`wiki/` 目录）
- 产品系列介绍、公开规格与定价

## 目录

```
newwo-wiki/
├─ wiki/                        # Wiki 页面源文件
│  ├─ Home.md                   # 首页，系列导航
│  ├─ 产品总览.md                # 全部公开产品
│  ├─ 耘光-YG.md
│  ├─ 联空-LK.md
│  ├─ 瞰空-KK.md
│  └─ 枢空-SK.md
└─ scripts/gen_from_product.py  # 从私有主数据仓生成页面
```

## 生成方式

Wiki 页面由内部私有仓 `newowo-product` 自动生成，不手工维护：

```bash
python scripts/gen_from_product.py "C:\path\to\newowo-product"
```

## 内容红线

公开发布的内容**只能**包含：产品名称、规格说明、SKU、版本号、公开定价、上市时间。

**禁止**出现：成本价、内部价格、负责人、内部编号、供应商信息。

## 许可

Copyright © NewWo Technology. 未经授权，禁止转载或商用。
