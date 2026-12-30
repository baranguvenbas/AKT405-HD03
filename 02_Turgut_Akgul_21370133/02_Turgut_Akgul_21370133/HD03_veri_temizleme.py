from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd


def read_csv(path: Path) -> pd.DataFrame:
    try:
        return pd.read_csv(
            path,
            sep=";",
            encoding="utf-8-sig",
            dtype=str,
        )
    except UnicodeDecodeError:
        return pd.read_csv(
            path,
            sep=";",
            encoding="cp1254",
            dtype=str,
        )


def to_numeric(series: pd.Series) -> pd.Series:
    return pd.to_numeric(
        series.astype(str).str.replace(",", ".", regex=False),
        errors="coerce",
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    data = args.data
    output = args.output
    output.mkdir(parents=True, exist_ok=True)

    risk_portfolio = read_csv(data / "risk_portfoyu.csv")
    risk_portfolio["maruziyet_gun_num"] = to_numeric(
        risk_portfolio["maruziyet_gun"]
    )
    duplicate_count = int(risk_portfolio.duplicated().sum())
    negative_count = int((risk_portfolio["maruziyet_gun_num"] < 0).sum())
    negative_unique = int(
        risk_portfolio.loc[
            risk_portfolio["maruziyet_gun_num"] < 0, "police_id"
        ].nunique()
    )
    unique_portfolio = int(risk_portfolio["police_id"].nunique())

    cleaning_rows = [
        {
            "kontrol": "risk_portfoyu_satir_sayisi",
            "deger": len(risk_portfolio),
            "karar": "Ham kayıt korunur.",
        },
        {
            "kontrol": "risk_portfoyu_benzersiz_police",
            "deger": unique_portfolio,
            "karar": "Aktif portföy evreni benzersiz police_id ile kurulur.",
        },
        {
            "kontrol": "tam_tekrar_satir",
            "deger": duplicate_count,
            "karar": "Poliçe düzeyinde ilk kayıt tutulur; ham veri korunur.",
        },
        {
            "kontrol": "negatif_maruziyet_satiri",
            "deger": negative_count,
            "karar": "Otomatik düzeltilmez; kaynak poliçe tarihleriyle uzlaştırılır.",
        },
        {
            "kontrol": "negatif_maruziyet_benzersiz_police",
            "deger": negative_unique,
            "karar": "Maruziyet-temelli sıklık hesaplarında ayrı karar gerekir.",
        },
    ]
    pd.DataFrame(cleaning_rows).to_csv(
        output / "veri_temizleme_kaydi.csv",
        sep=";",
        decimal=",",
        index=False,
    )

    policies = read_csv(data / "policeler.csv")
    claims = read_csv(data / "hasarlar.csv")
    claims["odenen_tazminat_num"] = to_numeric(
        claims["odenen_tazminat_nominal_tl"]
    )
    claims["toplam_tahmin_num"] = to_numeric(
        claims["toplam_tazminat_tahmini_nominal_tl"]
    )
    policies["maruziyet_yil_num"] = to_numeric(
        policies["maruziyet_yil"]
    )

    positive_paid = claims.loc[claims["odenen_tazminat_num"] > 0]
    exposure = float(policies["maruziyet_yil_num"].sum())
    claim_frequency = len(claims) / exposure
    risk_rows = [
        {
            "metrik": "policeler_satir_sayisi",
            "deger": len(policies),
            "birim": "satır",
        },
        {
            "metrik": "policeler_benzersiz_police",
            "deger": policies["police_id"].nunique(),
            "birim": "poliçe",
        },
        {
            "metrik": "hasar_dosyasi_sayisi",
            "deger": len(claims),
            "birim": "dosya",
        },
        {
            "metrik": "toplam_maruziyet",
            "deger": exposure,
            "birim": "poliçe-yılı",
        },
        {
            "metrik": "historik_hasar_sikligi",
            "deger": claim_frequency,
            "birim": "dosya/poliçe-yılı",
        },
        {
            "metrik": "pozitif_odeme_ortalama_nominal_tl",
            "deger": float(positive_paid["odenen_tazminat_num"].mean()),
            "birim": "nominal TL",
        },
        {
            "metrik": "pozitif_odeme_medyan_nominal_tl",
            "deger": float(positive_paid["odenen_tazminat_num"].median()),
            "birim": "nominal TL",
        },
        {
            "metrik": "pozitif_tahmin_ortalama_nominal_tl",
            "deger": float(
                claims.loc[claims["toplam_tahmin_num"] > 0][
                    "toplam_tahmin_num"
                ].mean()
            ),
            "birim": "nominal TL",
        },
    ]
    pd.DataFrame(risk_rows).to_csv(
        output / "sirket_risk_gorusu.csv",
        sep=";",
        decimal=",",
        index=False,
        float_format="%.6f",
    )

    validation = {
        "risk_portfoyu_satir": len(risk_portfolio),
        "risk_portfoyu_benzersiz_police": unique_portfolio,
        "tam_tekrar_satir": duplicate_count,
        "negatif_maruziyet_satiri": negative_count,
        "negatif_maruziyet_benzersiz_police": negative_unique,
        "historik_hasar_sikligi": claim_frequency,
    }
    (output / "veri_validation.json").write_text(
        json.dumps(validation, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
