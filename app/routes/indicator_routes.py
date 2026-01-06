from fastapi import APIRouter, HTTPException
import pandas as pd
from app.chart import build_plotly
from app.models import ChartRequest, ChartResponse
from app.service.indicator_service import apply_indicator
from app.utils import process_json  # Tambahkan fungsi untuk parsing data

router = APIRouter()

@router.post("/indicator", response_model=ChartResponse)
async def generate_indicator(request: ChartRequest):
    try:
        # Parsing data yang diterima agar fleksibel
        df = process_json(request.content)

        # Tentukan indikator yang akan digunakan (misalnya EMA, ATR, dll)
        indicator_name = request.chartarguments.indicator if request.chartarguments else None
        if not indicator_name:
            raise HTTPException(status_code=400, detail="Indicator must be specified")

        # Terapkan indikator pada data
        df = apply_indicator(df, indicator_name, column_mapping={"value": "Value"}, **request.chartarguments.dict())

        # Generate grafik atau data yang diinginkan
        chart_type = "line"  # Default ke grafik line jika tidak ada pilihan grafik
        encoded_image = build_plotly(df, chart_type, request.chartarguments)

        return ChartResponse(
            is_ok="ok",
            msg=f"{indicator_name.upper()} chart generated successfully",
            attachment={"data": encoded_image, "mimetype": "image/png"},
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating chart: {e}")

# from fastapi import APIRouter
# import pandas as pd
# from app.models import ChartRequest, ChartResponse
# from app.service.indicator_service import apply_indicator

# router = APIRouter()

# @router.post("/ema", response_model=ChartResponse)
# async def generate_ema(request: ChartRequest):
#     df = pd.DataFrame(request.content)
#     df["EMA"] = apply_indicator(df, "ema", column="Value", span=12)
#     return ChartResponse(
#         is_ok="ok",
#         msg="EMA chart generated",
#         attachment={"data": df.to_json(), "mimetype": "application/json"},
#     )
