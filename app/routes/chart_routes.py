from fastapi import APIRouter, HTTPException
from app.models import ChartRequest, ChartResponse
from app.chart import build_plotly, build_matplotlib, choose_engine, infer_chart_type
from app.utils import process_json
from app.service.indicator_service import apply_indicator

router = APIRouter()

@router.post("/", response_model=ChartResponse)
async def generate_chart(request: ChartRequest):
    try:
        # Parsing data dan memilih jenis grafik
        df = process_json(request.content)
        chart_type = infer_chart_type(df, request.chartarguments.title)  # Infer chart type from data
        args = request.chartarguments or {}
        
        # Apply indicator if requested
        indicator_name = args.indicator if args.indicator else None
        if indicator_name:
            df = apply_indicator(df, indicator_name, column_mapping={"value": "Value"})
        
        # Pilih engine untuk pembuatan grafik
        engine = choose_engine(df, args.engine)
        
        # Buat grafik menggunakan Plotly atau Matplotlib
        encoded_image = build_plotly(df, chart_type, args) if engine == "plotly" else build_matplotlib(df, chart_type, args)

        return ChartResponse(
            is_ok="ok",
            msg=f"{chart_type.capitalize()} chart generated successfully",
            attachment={"data": encoded_image, "mimetype": "image/png"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating chart: {e}")
