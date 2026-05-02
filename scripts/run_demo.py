import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_PATH = ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from backfireindex_agent.pipelines.demo_pipeline import DemoPipeline


def main() -> None:
    demo_path = Path(__file__).resolve().parent.parent / "examples" / "demo_input.json"
    output_path = Path(__file__).resolve().parent.parent / "examples" / "demo_output.json"

    pipeline = DemoPipeline()
    report = pipeline.run(str(demo_path))

    print(report.markdown_report)

    output_data = {
        "video_id": report.video_id,
        "title": report.title,
        "risk_score": report.risk_score,
        "risk_level": report.risk_level,
        "backfire_index": report.backfire_index,
        "key_findings": report.key_findings,
        "recommendations": report.recommendations,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as handle:
        import json

        json.dump(output_data, handle, ensure_ascii=False, indent=2)

    print(f"\nDemo output saved to: {output_path}")


if __name__ == "__main__":
    main()
