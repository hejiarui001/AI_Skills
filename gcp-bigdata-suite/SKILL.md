---
name: gcp-bigdata-suite
version: 4.0.0
description: "GCP 大数据全栈套件：BigQuery/BQML/BigFrames、GCS/gcsfuse、Composer/Airflow、dbt/Dataform/Dataflow/Spark 与 ADC 治理。Trigger on: BigQuery, GCS, gcsfuse, Composer, Airflow, dbt, Dataform, Dataflow, Dataproc, Bigtable。"
license: Apache-2.0
metadata:
  version: v4.0.0
  author: Antigravity
---

# GCP 云原生大数据全栈套件 (GCP BigData Suite) v4.0

整合原 `bigquery-master`、`gcs-storage-suite`、`gcp-airflow-composer-suite`、`gcp-data-engineering` 与 `gcp-governance-assets` 五大套件为统一入口，消除零用高频常驻 Token 税。历史拆分独立版仍永久留存于 Git Tag `v3.3.0`（`git show v3.3.0:<old-skill>/SKILL.md`）。

---

## 1. 五大子域能力路由矩阵

| 子域模块 | 核心技术与军规要点 | 概览手册 (`references/overviews/`) | 深度资料与脚本目录 |
| :--- | :--- | :--- | :--- |
| **BigQuery 数仓与 AI/ML** | 禁全表 `SELECT *`、分区过滤与 Cluster、BQML/GenAI 函数、BigFrames 下推、GQL 图查询、DTS 巡检 | [`bigquery.md`](references/overviews/bigquery.md) | `references/bigquery/` · `scripts/bigquery/bigquery_dts.py` |
| **GCS 存储与 FUSE** | 统一桶级权限 + 防公网、冷热生命周期与软删除、`gcloud storage` 替代 `gsutil`、gcsfuse 缓存、IAM 审计 | [`gcs.md`](references/overviews/gcs.md) | `references/gcs/` · `scripts/gcs/` |
| **Composer & Airflow** | Airflow 2/3 TaskFlow (`@dag`/`@task`)、禁 DAG 顶层 DB/API 调用、弹性扩缩容、OOM/Scheduler RCA、`deployment.yaml` | [`airflow_composer.md`](references/overviews/airflow_composer.md) | `references/airflow_composer/` |
| **数据管道与 Bigtable** | dbt/Dataform SQLX、Beam/Dataflow Flex 模板、Dataproc Serverless Spark、Iceberg 编目、Bigtable Hash RowKey | [`data_engineering.md`](references/overviews/data_engineering.md) | `references/data_engineering/` · `scripts/data_engineering/` |
| **治理、资产与数据大屏** | ADC Step 0 认证探针、Dataplex 资产发现、强制成本归属标签、Schema 映射、React/Streamlit 大屏 | [`governance_assets.md`](references/overviews/governance_assets.md) | `references/governance_assets/` · `examples/governance_assets/` |

---

## 2. 执行红线

1. **认证前置**：执行任何 `gcloud`/`bq`/SDK 脚本前先验证 ADC 凭据链（`gcloud auth print-access-token` 或 `GOOGLE_APPLICATION_CREDENTIALS`）。
2. **高危拦截**：涉及表/数据集/存储桶删除或覆盖时，联动 `accidental-data-loss-prevention` 强制二次确认。
3. **成本与挂载防御**：BigQuery 查询必带分区过滤；`gcsfuse` 多进程写入需用临时中间文件防覆写；PySpark/Pandas 严禁在 Airflow Worker 原地执行。
