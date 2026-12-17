"""
UBER NCR MOBILITY INTELLIGENCE DASHBOARD GENERATOR (v2.0)
Recreates the exact visual design language of Nebula Ops / Account Overview:
- Left Sidebar Navigation Rail with Active Page Highlight and Live System Telemetry
- Top Header Panel with Page Title, Subtitle, and Live Badges
- 4 Glowing KPI Metric Cards Row
- Area Charts with Luminous Gradient Fill (Traffic Trend / Revenue Growth)
- Load Distribution Donut Charts with Glowing Rings
- Event Monitor Dark Matrix Tables with Alternating Rows
- Sensor Blocks Horizontal Performance Bars
"""

import json
import zipfile
import secrets
import os

TABLE_NAME = "cleaned_ncr_ride_bookings_"

def make_hex_id():
    return secrets.token_hex(10)

def create_col_ref(col_name):
    return {
        "Column": {
            "Expression": {
                "SourceRef": {
                    "Entity": TABLE_NAME
                }
            },
            "Property": col_name
        }
    }

def create_agg_ref(col_name, func=5):
    # func: 0 = Sum, 1 = Avg, 2 = DistinctCount, 3 = Min, 4 = Max, 5 = CountNonNull
    return {
        "Aggregation": {
            "Expression": {
                "Column": {
                    "Expression": {
                        "SourceRef": {
                            "Entity": TABLE_NAME
                        }
                    },
                    "Property": col_name
                }
            },
            "Function": func
        }
    }

def make_title_object(title_text):
    return {
        "title": [
            {
                "properties": {
                    "show": {
                        "expr": {
                            "Literal": {
                                "Value": "true"
                            }
                        }
                    },
                    "text": {
                        "expr": {
                            "Literal": {
                                "Value": f"'{title_text}'"
                            }
                        }
                    }
                }
            }
        ]
    }

def make_sidebar(name, active_idx=0):
    nav_items = [
        ("01. Overview", "[LIVE]"),
        ("02. Demand & Fleet", "[ACTIVE]"),
        ("03. Cancellations", "[ALERT]"),
        ("04. Spatial Corridors", "[MAP]"),
        ("05. CSAT & Quality", "[CSAT]")
    ]
    
    text_runs = [
        {"value": "⚡ UBER OPS\n", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "16pt", "fontStyle": "bold", "color": "#00F2FE"}},
        {"value": "NCR Mobility Telemetry v2.0\n\n", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "9pt", "color": "#64748B"}},
        {"value": "NAVIGATION MENU\n", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "8pt", "fontStyle": "bold", "color": "#94A3B8"}},
    ]
    
    for i, (title, badge) in enumerate(nav_items):
        if i == active_idx:
            text_runs.append({"value": f"▶ {title}   {badge}\n", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "11pt", "fontStyle": "bold", "color": "#00F2FE"}})
        else:
            text_runs.append({"value": f"   {title}\n", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "10pt", "color": "#94A3B8"}})
            
    text_runs.extend([
        {"value": "\n\n\n\n\nSYSTEM TELEMETRY\n", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "8pt", "fontStyle": "bold", "color": "#94A3B8"}},
        {"value": "Dataset: ", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "9pt", "color": "#64748B"}},
        {"value": "150,000 Bookings\n", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "9pt", "color": "#00F2FE"}},
        {"value": "Geography: ", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "9pt", "color": "#64748B"}},
        {"value": "Delhi-NCR Tri-city\n", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "9pt", "color": "#F1F5F9"}},
        {"value": "Fleet Mix: ", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "9pt", "color": "#64748B"}},
        {"value": "7 Vehicle Categories\n", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "9pt", "color": "#F1F5F9"}},
        {"value": "Model Sync: ", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "9pt", "color": "#64748B"}},
        {"value": "VertiPaq Active ●", "textRunStyle": {"fontFamily": "Segoe UI", "fontSize": "9pt", "fontStyle": "bold", "color": "#00F5A0"}}
    ])
    
    return {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.8.0/schema.json",
        "name": name,
        "position": {
            "x": 20,
            "y": 20,
            "z": 1000,
            "width": 270,
            "height": 1040,
            "tabOrder": 1000
        },
        "visual": {
            "visualType": "textbox",
            "objects": {
                "general": [
                    {
                        "properties": {
                            "paragraphs": [
                                {
                                    "textRuns": text_runs
                                }
                            ]
                        }
                    }
                ]
            }
        }
    }

def make_header(name, title_text, subtitle_text):
    return {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.8.0/schema.json",
        "name": name,
        "position": {
            "x": 310,
            "y": 20,
            "z": 1100,
            "width": 1590,
            "height": 65,
            "tabOrder": 1100
        },
        "visual": {
            "visualType": "textbox",
            "objects": {
                "general": [
                    {
                        "properties": {
                            "paragraphs": [
                                {
                                    "textRuns": [
                                        {
                                            "value": f"{title_text}   ",
                                            "textRunStyle": {
                                                "fontFamily": "Segoe UI",
                                                "fontSize": "15pt",
                                                "fontStyle": "bold",
                                                "color": "#FFFFFF"
                                            }
                                        },
                                        {
                                            "value": "[ STATUS: LIVE TELEMETRY | NCR REGION ]\n",
                                            "textRunStyle": {
                                                "fontFamily": "Segoe UI",
                                                "fontSize": "9pt",
                                                "fontStyle": "bold",
                                                "color": "#00F2FE"
                                            }
                                        },
                                        {
                                            "value": subtitle_text,
                                            "textRunStyle": {
                                                "fontFamily": "Segoe UI",
                                                "fontSize": "9.5pt",
                                                "color": "#94A3B8"
                                            }
                                        }
                                    ]
                                }
                            ]
                        }
                    }
                ]
            }
        }
    }

def make_card(name, x, y, width, height, title_text, col_name, func=5, display_name=None):
    if display_name is None:
        display_name = title_text
    func_names = {0: "Sum", 1: "Avg", 2: "DistinctCount", 3: "Min", 4: "Max", 5: "CountNonNull"}
    fn = func_names.get(func, "CountNonNull")
    qref = f"{fn}({TABLE_NAME}.{col_name})"
    
    return {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.8.0/schema.json",
        "name": name,
        "position": {
            "x": x,
            "y": y,
            "z": 2000,
            "width": width,
            "height": height,
            "tabOrder": 2000
        },
        "visual": {
            "visualType": "card",
            "query": {
                "queryState": {
                    "Values": {
                        "projections": [
                            {
                                "field": create_agg_ref(col_name, func),
                                "queryRef": qref,
                                "nativeQueryRef": display_name,
                                "displayName": display_name
                            }
                        ]
                    }
                }
            },
            "objects": make_title_object(title_text)
        }
    }

def make_chart(name, visual_type, x, y, width, height, title_text, cat_col, val_col, func=5, val_display=None):
    if val_display is None:
        val_display = val_col
    func_names = {0: "Sum", 1: "Avg", 2: "DistinctCount", 3: "Min", 4: "Max", 5: "CountNonNull"}
    fn = func_names.get(func, "CountNonNull")
    qref_cat = f"{TABLE_NAME}.{cat_col}"
    qref_val = f"{fn}({TABLE_NAME}.{val_col})"

    return {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.8.0/schema.json",
        "name": name,
        "position": {
            "x": x,
            "y": y,
            "z": 3000,
            "width": width,
            "height": height,
            "tabOrder": 3000
        },
        "visual": {
            "visualType": visual_type,
            "query": {
                "queryState": {
                    "Category": {
                        "projections": [
                            {
                                "field": create_col_ref(cat_col),
                                "queryRef": qref_cat,
                                "nativeQueryRef": cat_col,
                                "active": True
                            }
                        ]
                    },
                    "Y": {
                        "projections": [
                            {
                                "field": create_agg_ref(val_col, func),
                                "queryRef": qref_val,
                                "nativeQueryRef": val_display,
                                "displayName": val_display
                            }
                        ]
                    }
                }
            },
            "objects": make_title_object(title_text)
        }
    }

def make_table(name, x, y, width, height, title_text, columns_info):
    projections = []
    for col_info in columns_info:
        col_name = col_info["col"]
        func = col_info.get("func")
        disp = col_info.get("display", col_name)
        if func is not None:
            func_names = {0: "Sum", 1: "Avg", 2: "DistinctCount", 3: "Min", 4: "Max", 5: "CountNonNull"}
            fn = func_names.get(func, "CountNonNull")
            qref = f"{fn}({TABLE_NAME}.{col_name})"
            fld = create_agg_ref(col_name, func)
        else:
            qref = f"{TABLE_NAME}.{col_name}"
            fld = create_col_ref(col_name)
        projections.append({
            "field": fld,
            "queryRef": qref,
            "nativeQueryRef": disp,
            "displayName": disp
        })

    return {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.8.0/schema.json",
        "name": name,
        "position": {
            "x": x,
            "y": y,
            "z": 4000,
            "width": width,
            "height": height,
            "tabOrder": 4000
        },
        "visual": {
            "visualType": "tableEx",
            "query": {
                "queryState": {
                    "Values": {
                        "projections": projections
                    }
                }
            },
            "objects": make_title_object(title_text)
        }
    }

def make_page_json(page_id, display_name):
    return {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.1.0/schema.json",
        "name": page_id,
        "displayName": display_name,
        "displayOption": "FitToPage",
        "height": 1080,
        "width": 1920,
        "objects": {
            "background": [
                {
                    "properties": {
                        "color": {
                            "solid": {
                                "color": {
                                    "expr": {
                                        "Literal": {
                                            "Value": "'#070A13'"
                                        }
                                    }
                                }
                            }
                        },
                        "transparency": {
                            "expr": {
                                "Literal": {
                                    "Value": "0D"
                                }
                            }
                        }
                    }
                }
            ],
            "outspace": [
                {
                    "properties": {
                        "color": {
                            "solid": {
                                "color": {
                                    "expr": {
                                        "Literal": {
                                            "Value": "'#070A13'"
                                        }
                                    }
                                }
                            }
                        },
                        "transparency": {
                            "expr": {
                                "Literal": {
                                    "Value": "0D"
                                }
                            }
                        }
                    }
                }
            ]
        }
    }

# 5 Pages Configuration matching the reference aesthetics
PAGES_CONFIG = [
    {
        "id": "5a7b776950de61b7b6c9",
        "displayName": "Overview",
        "active_idx": 0,
        "header_title": "Instrument Panel • Executive Operations Pulse",
        "header_sub": "High-level metrics • National Capital Region • Dark Blue Telemetry UI",
        "kpis": [
            ("TOTAL THROUGHPUT", "Booking ID", 5, "150,000 Bookings"),
            ("GROSS REVENUE", "Booking Value", 0, "Gross Revenue (₹)"),
            ("TOTAL DISTANCE", "Ride Distance", 0, "Distance Logged (km)"),
            ("DRIVER CSAT", "Driver Ratings", 1, "Avg Driver Rating"),
        ],
        "visuals_row1": [
            # Traffic Trend (Area Chart) matching Image 2
            ("areaChart", 310, 222, 1050, 405, "Traffic Trend • Daily Ride Booking Trajectory (Requests / Time)", "Date", "Booking ID", 5, "Ride Requests"),
            # Load Distribution (Donut Chart) matching Image 2
            ("donutChart", 1380, 222, 520, 405, "Load Distribution • Service Share by Booking Status", "Booking Status", "Booking ID", 5, "Bookings"),
        ],
        "visuals_row2": [
            # Event Monitor (Table) matching Image 2
            ("tableEx", 310, 642, 780, 418, "Event Monitor • Live Ride Dispatch Corridors", [
                {"col": "Pickup Location", "display": "Origin"},
                {"col": "Drop Location", "display": "Destination"},
                {"col": "Vehicle Type", "display": "Fleet"},
                {"col": "Booking ID", "func": 5, "display": "Dispatches"},
                {"col": "Booking Value", "func": 1, "display": "Avg Fare (₹)"}
            ]),
            # Segments user count (Clustered Column) matching Image 1
            ("clusteredColumnChart", 1110, 642, 790, 418, "Fleet Segment Volumes • Auto, Mini, Sedan, Bike & XL", "Vehicle Type", "Booking ID", 5, "Trips"),
        ]
    },
    {
        "id": "6b8c887a61ef72c8c7da",
        "displayName": "Demand & Fleet",
        "active_idx": 1,
        "header_title": "Demand Analytics & Fleet Dynamics",
        "header_sub": "24-Hour Temporal Curve, Peak Allocation & Turnaround Performance",
        "kpis": [
            ("TOTAL DEMAND VOLUME", "Booking ID", 5, "Total Bookings"),
            ("AVG ARRIVAL (VTAT)", "Avg VTAT", 1, "Avg VTAT (min)"),
            ("CUSTOMER WAIT (CTAT)", "Avg CTAT", 1, "Avg CTAT (min)"),
            ("AVG TRIP DISTANCE", "Ride Distance", 1, "Avg Distance (km)"),
        ],
        "visuals_row1": [
            # 24-Hour Hourly Ride Demand Curve (Area Chart)
            ("areaChart", 310, 222, 1050, 405, "24-Hour Hourly Ride Demand Trajectory (Hourly Traffic Surge)", "Hour", "Booking ID", 5, "Hourly Bookings"),
            # VTAT Category Donut Chart
            ("donutChart", 1380, 222, 520, 405, "Pickup Latency Profile • VTAT Efficiency Segments", "VTAT_Category", "Booking ID", 5, "Bookings"),
        ],
        "visuals_row2": [
            # Time slot fleet demand
            ("clusteredColumnChart", 310, 642, 780, 418, "Time Slot Allocation • Morning, Evening & Night Peaks", "Time_Slot", "Booking ID", 5, "Bookings"),
            # Driver Arrival Time (VTAT Minutes) by Vehicle (Sensor Blocks horizontal bars)
            ("clusteredBarChart", 1110, 642, 790, 418, "Sensor Blocks • Driver Arrival Latency (VTAT min) by Vehicle", "Vehicle Type", "Avg VTAT", 1, "Avg VTAT (min)"),
        ]
    },
    {
        "id": "7c9d998b72f083d9d8eb",
        "displayName": "Cancellations",
        "active_idx": 2,
        "header_title": "Cancellation Diagnostics & Unfulfilled Demand",
        "header_sub": "Driver Drops, Rider Abandonment & Supply Shortage Root Cause Diagnostics",
        "kpis": [
            ("DRIVER DROPS", "Cancelled Rides by Driver", 0, "Driver Cancellations"),
            ("RIDER ABANDONMENT", "Cancelled Rides by Customer", 0, "Customer Drops"),
            ("NO DRIVER FOUND", "Is_Unfulfilled_No_Driver", 0, "Supply Deficits"),
            ("INCOMPLETE TRIPS", "Incomplete Rides", 0, "Incomplete Rides"),
        ],
        "visuals_row1": [
            ("clusteredBarChart", 310, 222, 780, 405, "Primary Root Causes • Driver-Initiated Cancellations", "Driver Cancellation Reason", "Cancelled Rides by Driver", 0, "Drops"),
            ("clusteredBarChart", 1110, 222, 790, 405, "Primary Root Causes • Customer-Initiated Cancellations", "Reason for cancelling by Customer", "Cancelled Rides by Customer", 0, "Drops"),
        ],
        "visuals_row2": [
            ("areaChart", 310, 642, 780, 418, "Hourly Driver Drop Spikes • Supply Bottleneck Window", "Hour", "Cancelled Rides by Driver", 0, "Cancellations"),
            ("clusteredColumnChart", 1110, 642, 790, 418, "Cancellation Attrition Across Fleet Categories", "Vehicle Type", "Cancelled Rides by Driver", 0, "Cancellations"),
        ]
    },
    {
        "id": "8daea09c830194eae9fc",
        "displayName": "Spatial Corridors",
        "active_idx": 3,
        "header_title": "NCR Spatial & Route Intelligence",
        "header_sub": "Top Origin Hubs, Drop Destinations & Travel Corridor Unit Economics",
        "kpis": [
            ("TOTAL CORRIDOR TRIPS", "Booking ID", 5, "Total Trips"),
            ("CORRIDOR DISTANCE", "Ride Distance", 0, "Distance Logged (km)"),
            ("GROSS FARE RECOVERED", "Booking Value", 0, "Gross Revenue (₹)"),
            ("AVG TRIP DISTANCE", "Ride Distance", 1, "Avg Distance (km)"),
        ],
        "visuals_row1": [
            ("clusteredBarChart", 310, 222, 780, 405, "Top Origin Hubs • Pickup Attraction Volume", "Pickup Location", "Booking ID", 5, "Bookings"),
            ("clusteredBarChart", 1110, 222, 790, 405, "Top Destination Hubs • Traffic Inflow Density", "Drop Location", "Booking ID", 5, "Bookings"),
        ],
        "visuals_row2": [
            ("clusteredBarChart", 310, 642, 700, 418, "Origin Pickup Latency (Avg VTAT min by Origin)", "Pickup Location", "Avg VTAT", 1, "Avg VTAT (min)"),
            ("tableEx", 1030, 642, 870, 418, "Event Monitor • Top NCR Route Corridors Summary", [
                {"col": "Pickup Location", "display": "Origin Hub"},
                {"col": "Drop Location", "display": "Destination"},
                {"col": "Booking ID", "func": 5, "display": "Total Trips"},
                {"col": "Ride Distance", "func": 1, "display": "Avg Distance (km)"},
                {"col": "Booking Value", "func": 1, "display": "Avg Fare (₹)"}
            ]),
        ]
    },
    {
        "id": "9ebfb1ad9412a5fbf00d",
        "displayName": "CSAT & Quality",
        "active_idx": 4,
        "header_title": "Service Quality, Ratings & Payment Experience",
        "header_sub": "Rider CSAT, Driver Partner Ratings & Multi-Channel Payment Adoption",
        "kpis": [
            ("RIDER CSAT SCORE", "Customer Rating", 1, "Customer CSAT (★)"),
            ("DRIVER PARTNER SCORE", "Driver Ratings", 1, "Driver Rating (★)"),
            ("AVG TRIP FARE", "Booking Value", 1, "Avg Fare (₹)"),
            ("CUSTOMER WAIT TIME", "Avg CTAT", 1, "Avg CTAT (min)"),
        ],
        "visuals_row1": [
            ("clusteredColumnChart", 310, 222, 515, 405, "Rider CSAT Rating (★) by Vehicle Fleet", "Vehicle Type", "Customer Rating", 1, "Customer Rating (★)"),
            ("clusteredColumnChart", 847, 222, 515, 405, "Driver Rating (★) by Vehicle Fleet", "Vehicle Type", "Driver Ratings", 1, "Driver Rating (★)"),
            ("donutChart", 1385, 222, 515, 405, "Payment Channel Adoption • UPI, Cards & Cash", "Payment Method", "Booking ID", 5, "Bookings"),
        ],
        "visuals_row2": [
            ("areaChart", 310, 642, 780, 418, "Driver Rating Trajectory Across 2024", "Date", "Driver Ratings", 1, "Driver Rating (★)"),
            ("tableEx", 1110, 642, 790, 418, "Scorecard • Fleet Quality & Unit Economics", [
                {"col": "Vehicle Type", "display": "Fleet Category"},
                {"col": "Booking ID", "func": 5, "display": "Trips"},
                {"col": "Customer Rating", "func": 1, "display": "Rider Rating"},
                {"col": "Driver Ratings", "func": 1, "display": "Driver Rating"},
                {"col": "Avg VTAT", "func": 1, "display": "Avg VTAT (min)"},
                {"col": "Booking Value", "func": 1, "display": "Avg Fare (₹)"}
            ]),
        ]
    }
]

def build_full_dashboard():
    source_pbix = "uber_backup.pbix" if os.path.exists("uber_backup.pbix") else "uber.pbix"
    with zipfile.ZipFile(source_pbix, "r") as z:
        theme = json.loads(z.read("Report/StaticResources/SharedResources/BaseThemes/Fluent2-CY26SU10.json").decode("utf-8"))

    # Ultra-Sleek Nebula Ops / Account Overview Cyber Dark Neon Theme
    theme["name"] = "NebulaCyberOps"
    theme["dataColors"] = [
        "#00F2FE",  # Electric Neon Cyan
        "#9D4EDD",  # Radiant Violet
        "#00A3FF",  # Bright Sky Blue
        "#FF007F",  # Neon Pink / Magenta
        "#00DFD8",  # Vibrant Teal
        "#FFB703",  # Amber Gold
        "#4361EE",  # Royal Blue
        "#38EF7D",  # Mint Emerald
        "#7928CA",  # Deep Purple
        "#FF5E7E"   # Radiant Coral
    ]
    theme["background"] = "#070A13"
    theme["backgroundLight"] = "#0D1527"
    theme["backgroundNeutral"] = "#101B33"
    theme["backgroundDark"] = "#05070D"
    theme["foreground"] = "#FFFFFF"
    theme["foregroundNeutralSecondary"] = "#94A3B8"
    theme["foregroundNeutralTertiary"] = "#64748B"
    theme["foregroundNeutralLight"] = "#334155"
    theme["tableAccent"] = "#00F2FE"

    # Styling all visuals to look like rounded dark telemetry cards
    theme["visualStyles"] = {
        "*": {
            "*": {
                "background": [
                    {
                        "show": True,
                        "color": {"solid": {"color": "#0D1527"}},
                        "transparency": 0
                    }
                ],
                "border": [
                    {
                        "show": True,
                        "color": {"solid": {"color": "#1A2847"}},
                        "radius": 12
                    }
                ],
                "title": [
                    {
                        "show": True,
                        "fontColor": {"solid": {"color": "#00F2FE"}},
                        "fontSize": 11,
                        "fontFamily": "Segoe UI Semibold"
                    }
                ],
                "labels": [
                    {
                        "color": {"solid": {"color": "#FFFFFF"}}
                    }
                ],
                "categoryAxis": [
                    {
                        "labelColor": {"solid": {"color": "#94A3B8"}},
                        "gridlineColor": {"solid": {"color": "#162238"}},
                        "gridlineStyle": "dotted"
                    }
                ],
                "valueAxis": [
                    {
                        "labelColor": {"solid": {"color": "#94A3B8"}},
                        "gridlineColor": {"solid": {"color": "#162238"}},
                        "gridlineStyle": "dotted"
                    }
                ],
                "legend": [
                    {
                        "labelColor": {"solid": {"color": "#CBD5E1"}}
                    }
                ]
            }
        },
        "card": {
            "*": {
                "labels": [
                    {
                        "color": {"solid": {"color": "#00F2FE"}},
                        "fontSize": 24,
                        "fontFamily": "Segoe UI Bold"
                    }
                ],
                "categoryLabels": [
                    {
                        "show": False
                    }
                ]
            }
        },
        "tableEx": {
            "*": {
                "grid": [
                    {
                        "outlineColor": {"solid": {"color": "#1A2847"}},
                        "gridVertical": False,
                        "gridHorizontal": True,
                        "gridHorizontalColor": {"solid": {"color": "#162238"}}
                    }
                ],
                "columnHeaders": [
                    {
                        "fontColor": {"solid": {"color": "#00F2FE"}},
                        "backColor": {"solid": {"color": "#101B33"}},
                        "fontFamily": "Segoe UI Semibold"
                    }
                ],
                "values": [
                    {
                        "fontColorPrimary": {"solid": {"color": "#F1F5F9"}},
                        "backColorPrimary": {"solid": {"color": "#0D1527"}},
                        "fontColorSecondary": {"solid": {"color": "#F1F5F9"}},
                        "backColorSecondary": {"solid": {"color": "#0A1020"}}
                    }
                ]
            }
        },
        "page": {
            "*": {
                "background": [
                    {
                        "color": {"solid": {"color": "#070A13"}},
                        "transparency": 0
                    }
                ],
                "outspace": [
                    {
                        "color": {"solid": {"color": "#070A13"}},
                        "transparency": 0
                    }
                ]
            }
        }
    }

    # Pages JSON
    pages_json = {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.1.0/schema.json",
        "pageOrder": [p["id"] for p in PAGES_CONFIG],
        "activePageName": PAGES_CONFIG[0]["id"]
    }

    # Collect entries
    entries = {}
    entries["Report/StaticResources/SharedResources/BaseThemes/Fluent2-CY26SU10.json"] = json.dumps(theme, indent=2).encode("utf-8")
    entries["Report/definition/pages/pages.json"] = json.dumps(pages_json, indent=2).encode("utf-8")

    # Generate page.json and visual.json for all 5 pages
    for p in PAGES_CONFIG:
        page_id = p["id"]
        entries[f"Report/definition/pages/{page_id}/page.json"] = json.dumps(make_page_json(page_id, p["displayName"]), indent=2).encode("utf-8")

        # 1. Left Sidebar Navigation Visual (runs full height)
        sb_id = make_hex_id()
        sb_json = make_sidebar(sb_id, p["active_idx"])
        entries[f"Report/definition/pages/{page_id}/visuals/{sb_id}/visual.json"] = json.dumps(sb_json, indent=2).encode("utf-8")

        # 2. Top Header Bar Visual
        hb_id = make_hex_id()
        hb_json = make_header(hb_id, p["header_title"], p["header_sub"])
        entries[f"Report/definition/pages/{page_id}/visuals/{hb_id}/visual.json"] = json.dumps(hb_json, indent=2).encode("utf-8")

        # 3. 4 Top KPI Cards Row
        card_xs = [310, 713, 1116, 1519]
        for i, kpi in enumerate(p["kpis"]):
            card_id = make_hex_id()
            c_json = make_card(card_id, card_xs[i], 95, 380, 115, kpi[0], kpi[1], kpi[2], kpi[3])
            entries[f"Report/definition/pages/{page_id}/visuals/{card_id}/visual.json"] = json.dumps(c_json, indent=2).encode("utf-8")

        # 4. Row 1 visuals
        for vis in p["visuals_row1"]:
            vis_id = make_hex_id()
            vtype, vx, vy, vw, vh, vtitle, vcat, vval, vfunc, vdisp = vis
            v_json = make_chart(vis_id, vtype, vx, vy, vw, vh, vtitle, vcat, vval, vfunc, vdisp)
            entries[f"Report/definition/pages/{page_id}/visuals/{vis_id}/visual.json"] = json.dumps(v_json, indent=2).encode("utf-8")

        # 5. Row 2 visuals
        for vis in p["visuals_row2"]:
            vis_id = make_hex_id()
            vtype = vis[0]
            if vtype == "tableEx":
                vx, vy, vw, vh, vtitle, col_defs = vis[1], vis[2], vis[3], vis[4], vis[5], vis[6]
                v_json = make_table(vis_id, vx, vy, vw, vh, vtitle, col_defs)
            else:
                vx, vy, vw, vh, vtitle, vcat, vval, vfunc, vdisp = vis[1:]
                v_json = make_chart(vis_id, vtype, vx, vy, vw, vh, vtitle, vcat, vval, vfunc, vdisp)
            entries[f"Report/definition/pages/{page_id}/visuals/{vis_id}/visual.json"] = json.dumps(v_json, indent=2).encode("utf-8")

    # Read original zip and create new zip
    with zipfile.ZipFile(source_pbix, "r") as src_zip:
        orig_ct = src_zip.read("[Content_Types].xml").decode("utf-8-sig")
        clean_ct = orig_ct.replace('<Override PartName="/SecurityBindings" ContentType="" />', '')
        entries["[Content_Types].xml"] = ("\ufeff" + clean_ct).encode("utf-8")

        orig_settings = src_zip.read("Settings").decode("utf-16le")
        new_settings = orig_settings.replace("2.159.229.0", "2.159.883.0")
        entries["Settings"] = new_settings.encode("utf-16le")

        with zipfile.ZipFile("uber.pbix", "w") as dst_zip:
            for item in src_zip.infolist():
                if item.filename in entries:
                    continue
                if item.filename == "SecurityBindings":
                    continue
                if item.filename.startswith("Report/definition/pages/"):
                    continue
                data = src_zip.read(item.filename)
                dst_zip.writestr(item, data)

            for path, data in entries.items():
                dst_zip.writestr(path, data, compress_type=zipfile.ZIP_DEFLATED)

    print(f"Successfully generated uber.pbix with {len(PAGES_CONFIG)} pages and {len(entries)} report definition files!")

if __name__ == "__main__":
    build_full_dashboard()
