from pydantic import BaseModel
from typing import Optional, Union, List, Dict, Any

class ChartArguments(BaseModel):
    x: Optional[str] = "Label"
    y: Optional[str] = "Value"
    title: Optional[str] = None
    xlabel: Optional[str] = None
    ylabel: Optional[str] = None
    color: Optional[str] = None
    markers: bool = False
    orientation: Optional[str] = None
    engine: Optional[str] = None  # if None, default to automatic engine choice

# class ChartRequest(BaseModel):
#     content: Union[Dict[str, Any], List[Any]]  # Data input (JSON or list of data)
#     chartarguments: Optional[ChartArguments] = None

class ChartRequest(BaseModel):
    content: Union[str, Dict[str, Any], List[Any]]  # Flexibel menerima data dalam string, dict, atau list
    chartarguments: Optional[ChartArguments] = None
    
class ChartResponse(BaseModel):
    is_ok: str
    msg: str
    attachment: dict
