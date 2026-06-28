import json

bookings_csv = """booking_id,guest_id,guest_name,guest_city,segment,booking_channel,room_no,room_type,check_in,check_out,nights,rooms,guests,room_rate,discount_percent,payment_method,booking_status,room_revenue
B0001,G055,Maria Liem,Bitung,Couple,Website,212,Deluxe,2026-05-18,2026-05-19,1,1,2,935000,0,Debit Card,Completed,935000
B0002,G036,Andi Sompie,Makassar,Conference,Travel Agent,275,Superior,2026-05-13,2026-05-14,1,2,6,650000,10,Credit Card,Completed,1170000
B0003,G006,Peter Kawilarang,Makassar,Business,Booking.com,141,Standard,2026-05-22,2026-05-29,7,1,1,450000,10,QRIS,Completed,2835000
B0004,G011,Grace Kawilarang,Makassar,Business,Travel Agent,243,Standard,2026-05-24,2026-05-27,3,2,2,486000,0,Bank Transfer,Completed,2916000
B0005,G069,Grace Sompie,Balikpapan,Tourist,Travel Agent,295,Deluxe,2026-05-24,2026-05-26,2,1,2,1003000,0,Credit Card,Completed,2006000
B0006,G009,Michael Wijaya,Tondano,Family,Walk-in,436,Family,2026-06-05,2026-06-08,3,1,3,1100000,0,Bank Transfer,Completed,3300000
B0007,G075,Hana Sumual,Surabaya,Family,Website,213,Superior,2026-05-30,2026-06-05,6,1,3,767000,20,Debit Card,Completed,3681600
B0008,G050,Dewi Tendean,Singapore,Couple,Website,229,Superior,2026-05-04,2026-05-05,1,3,1,682500,0,QRIS,Completed,2047500
B0009,G021,Peter Liem,Jakarta,Couple,Traveloka,357,Suite,2026-05-08,2026-05-09,1,2,5,1425000,10,Debit Card,Completed,2565000
B0010,G001,Maya Wijaya,Balikpapan,Tourist,Website,110,Superior,2026-06-10,2026-06-11,1,1,2,715000,0,Cash,Cancelled,357500
B0011,G009,Clara Mandias,Tomohon,Conference,Website,438,Family,2026-05-20,2026-05-25,5,1,1,1045000,0,Bank Transfer,Completed,5225000
B0012,G052,Samuel Tendean,Singapore,Family,Booking.com,332,Family,2026-06-03,2026-06-04,1,3,5,1100000,20,Cash,Completed,2640000
B0013,G081,Maria Pangemanan,Bitung,Conference,Website,117,Standard,2026-05-02,2026-05-03,1,2,5,463500,5,Credit Card,Completed,880650
B0014,G053,Michael Kawilarang,Bitung,Family,Corporate,438,Standard,2026-06-12,2026-06-14,2,1,2,450000,15,Bank Transfer,Completed,765000
B0015,G014,Grace Tumbel,Tondano,Business,Travel Agent,375,Superior,2026-05-04,2026-05-06,2,2,6,682500,0,Bank Transfer,Completed,2730000
B0016,G070,Andi Wong,Tondano,Conference,Booking.com,186,Standard,2026-05-30,2026-05-31,1,1,1,463500,0,Bank Transfer,Completed,463500
B0017,G037,Hana Korompis,Tomohon,Business,Booking.com,198,Superior,2026-05-26,2026-05-27,1,1,2,650000,10,Credit Card,Cancelled,146250
B0018,G021,Maria Wong,Tomohon,Business,Walk-in,136,Standard,2026-06-04,2026-06-05,1,1,3,495000,15,QRIS,Cancelled,210375
B0019,G085,Robby Wijaya,Jakarta,Conference,Corporate,205,Standard,2026-05-26,2026-05-31,5,1,2,495000,0,E-Wallet,Completed,2475000
B0020,G073,Siti Wong,Singapore,Tourist,Booking.com,210,Deluxe,2026-05-26,2026-05-28,2,1,3,807500,0,QRIS,Completed,1615000
B0021,G079,David Liem,Singapore,Family,Traveloka,254,Standard,2026-05-05,2026-05-11,6,1,3,495000,15,E-Wallet,Completed,2524500
B0022,G027,Agnes Tumbel,Jakarta,Conference,Travel Agent,359,Standard,2026-05-17,2026-05-22,5,1,1,486000,0,Bank Transfer,Completed,2430000
B0023,G082,Daniel Sompie,Balikpapan,Business,Traveloka,383,Standard,2026-05-04,2026-05-10,6,1,4,450000,0,E-Wallet,Completed,2700000
B0024,G056,Rina Tan,Jakarta,Business,Corporate,287,Superior,2026-05-05,2026-05-06,1,2,2,715000,10,Cash,Completed,1287000
B0025,G031,Budi Sompie,Makassar,Conference,Traveloka,113,Suite,2026-05-16,2026-05-17,1,2,1,1770000,10,Debit Card,Completed,3186000
B0026,G014,Dewi Tan,Balikpapan,Family,Travel Agent,214,Deluxe,2026-05-27,2026-05-29,2,3,6,850000,5,Debit Card,Completed,4845000
B0027,G009,Daniel Sanger,Singapore,Business,Website,305,Suite,2026-05-20,2026-05-22,2,3,2,1575000,5,E-Wallet,Completed,8977500
B0028,G056,Samuel Wijaya,Makassar,Conference,Website,411,Family,2026-05-02,2026-05-05,3,1,3,1133000,5,QRIS,Completed,3229050
B0029,G088,Michael Sanger,Makassar,Government,Travel Agent,136,Standard,2026-05-13,2026-05-18,5,1,1,495000,0,E-Wallet,Cancelled,1237500
B0030,G042,Dewi Kim,Singapore,Tourist,Travel Agent,166,Family,2026-06-12,2026-06-15,3,3,1,1100000,20,Debit Card,Completed,7920000
B0031,G001,Kevin Kim,Tondano,Conference,Corporate,321,Superior,2026-06-13,2026-06-19,6,2,2,734500,5,QRIS,Completed,8373300
B0032,G085,Maya Wijaya,Bitung,Government,Corporate,520,Deluxe,2026-05-29,2026-05-31,2,1,2,807500,0,Debit Card,Completed,1615000
B0033,G010,Peter Wowor,Kuala Lumpur,Family,Walk-in,200,Deluxe,2026-05-13,2026-05-15,2,1,1,935000,15,E-Wallet,Completed,1589500
B0034,G090,David Tendean,Manado,Government,Walk-in,386,Deluxe,2026-05-16,2026-05-18,2,1,1,918000,5,Debit Card,Completed,1744200
B0035,G057,Maya Wowor,Singapore,Conference,Travel Agent,329,Family,2026-05-09,2026-05-10,1,3,4,1298000,20,Debit Card,Completed,3115200
B0036,G036,Peter Wong,Jakarta,Tourist,Travel Agent,221,Deluxe,2026-05-17,2026-05-19,2,3,2,960500,20,Credit Card,Completed,4610400
B0037,G053,Agnes Tendean,Makassar,Government,Website,132,Standard,2026-05-06,2026-05-11,5,1,2,450000,0,Debit Card,Completed,2250000
B0038,G050,Hana Pangemanan,Balikpapan,Government,Corporate,213,Suite,2026-06-07,2026-06-09,2,2,1,1545000,15,Credit Card,Cancelled,1313250
B0039,G069,Andi Sumual,Kuala Lumpur,Couple,Booking.com,389,Superior,2026-05-22,2026-05-23,1,2,6,682500,0,E-Wallet,Cancelled,682500
B0040,G059,Agnes Wijaya,Makassar,Business,Website,243,Standard,2026-05-09,2026-05-12,3,3,4,508500,5,Bank Transfer,Completed,4347675
"""

services_csv = """service_id,booking_id,service_date,department,item_description,quantity,unit_price,total_amount,payment_status
S0001,B0126,2026-06-05,Restaurant,Coffee Break,2,290379,580758,Paid
S0002,B0016,2026-05-30,Laundry,Regular Laundry,2,40706,81412,Paid
S0003,B0020,2026-05-26,Laundry,Dry Cleaning,4,53092,212368,Pending
S0004,B0118,2026-05-23,Restaurant,Coffee Break,1,476058,476058,Paid
S0005,B0037,2026-05-07,Airport Transfer,Airport Pickup,4,306428,1225712,Paid
S0006,B0046,2026-05-06,Restaurant,Breakfast Buffet,1,193326,193326,Charged to Room
S0007,B0127,2026-06-06,Laundry,Regular Laundry,4,99155,396620,Paid
S0008,B0085,2026-05-30,Restaurant,Lunch Package,3,409394,1228182,Paid
S0009,B0080,2026-05-30,Restaurant,Coffee Break,3,258640,775920,Paid
S0010,B0117,2026-05-14,Restaurant,Lunch Package,1,389455,389455,Charged to Room
S0011,B0016,2026-05-30,Laundry,Dry Cleaning,1,181089,181089,Paid
S0012,B0128,2026-05-31,Mini Bar,Soft Drink,4,95375,381500,Charged to Room
S0013,B0063,2026-05-31,Laundry,Express Laundry,1,114478,114478,Charged to Room
S0014,B0093,2026-05-13,Airport Transfer,Airport Drop-off,1,490116,490116,Paid
S0015,B0133,2026-06-05,Airport Transfer,Airport Pickup,3,314061,942183,Paid
S0016,B0117,2026-05-14,Restaurant,Dinner A la Carte,2,280721,561442,Paid
S0017,B0138,2026-05-14,Extra Bed,Extra Bed Charge,1,431018,431018,Charged to Room
S0018,B0023,2026-05-05,Meeting Room,Half-day Meeting Package,3,2941404,8824212,Paid
S0019,B0129,2026-05-21,Restaurant,Coffee Break,1,581676,581676,Charged to Room
S0020,B0150,2026-05-29,Extra Bed,Extra Bed Charge,1,449928,449928,Charged to Room
S0021,B0074,2026-05-04,Mini Bar,Mineral Water,3,131437,394311,Charged to Room
S0022,B0024,2026-05-05,Spa,Reflexology,3,624965,1874895,Paid
S0023,B0140,2026-06-03,Mini Bar,Chocolate,4,36154,144616,Paid
S0024,B0023,2026-05-05,Airport Transfer,Airport Pickup,1,495038,495038,Charged to Room
S0025,B0112,2026-06-12,Meeting Room,Half-day Meeting Package,2,4264482,8528964,Paid
S0026,B0099,2026-05-08,Restaurant,Room Service,1,533320,533320,Paid
S0027,B0102,2026-05-12,Laundry,Express Laundry,4,148206,592824,Charged to Room
S0028,B0022,2026-05-17,Restaurant,Breakfast Buffet,1,236712,236712,Paid
S0029,B0089,2026-05-04,Restaurant,Coffee Break,2,357870,715740,Paid
S0030,B0007,2026-06-02,Restaurant,Breakfast Buffet,2,172584,345168,Charged to Room
S0031,B0072,2026-05-10,Laundry,Regular Laundry,1,214651,214651,Paid
S0032,B0124,2026-06-04,Restaurant,Room Service,2,389313,778626,Paid
S0033,B0088,2026-05-15,Restaurant,Coffee Break,1,489913,489913,Paid
S0034,B0093,2026-05-14,Spa,Reflexology,3,529445,1588335,Paid
S0035,B0072,2026-05-11,Restaurant,Breakfast Buffet,3,368916,1106748,Pending
S0036,B0131,2026-05-07,Meeting Room,Half-day Meeting Package,1,4432128,4432128,Paid
S0037,B0046,2026-05-09,Airport Transfer,Airport Pickup,4,463489,1853956,Charged to Room
S0038,B0103,2026-05-22,Airport Transfer,Airport Drop-off,1,194555,194555,Pending
S0039,B0095,2026-05-26,Extra Bed,Extra Bed Charge,3,442741,1328223,Paid
S0040,B0131,2026-05-06,Airport Transfer,Airport Pickup,2,162877,325754,Charged to Room
"""

feedback_csv = """feedback_id,booking_id,feedback_date,rating,complaint_category,comment,repeat_guest_intention
F0001,B0076,2026-06-08,5,None,Good overall experience,Yes
F0002,B0025,2026-05-18,5,None,Breakfast was good,Maybe
F0003,B0116,2026-06-04,5,None,Service needs improvement,Yes
F0004,B0099,2026-05-11,2,Noise,Good overall experience,Yes
F0005,B0113,2026-05-25,4,None,Facilities need attention,Maybe
F0006,B0110,2026-05-14,4,None,Good overall experience,Yes
F0007,B0127,2026-06-09,4,None,Room was comfortable,No
F0008,B0101,2026-06-19,5,None,Would consider staying again,Yes
F0009,B0030,2026-06-18,3,Staff Response,Staff were helpful,Maybe
F0010,B0056,2026-05-20,4,None,Would consider staying again,Maybe
F0011,B0003,2026-05-29,5,None,Room was comfortable,Maybe
F0012,B0100,2026-06-07,3,Noise,Staff were helpful,Yes
F0013,B0027,2026-05-22,2,Food Quality,Room was comfortable,Yes
F0014,B0040,2026-05-12,4,Room Cleanliness,Service needs improvement,Yes
F0015,B0132,2026-05-22,4,None,Problem was handled but took time,Maybe
F0016,B0093,2026-05-17,3,Slow Check-in,Good overall experience,Yes
F0017,B0096,2026-05-29,5,None,Service needs improvement,Yes
F0018,B0138,2026-05-19,5,None,Service needs improvement,Maybe
F0019,B0032,2026-06-01,2,Staff Response,Room was comfortable,No
F0020,B0076,2026-06-07,2,Slow Check-in,Problem was handled but took time,Maybe
F0021,B0005,2026-05-26,5,None,Good overall experience,Maybe
F0022,B0078,2026-06-09,3,WiFi Issue,Good overall experience,Maybe
F0023,B0138,2026-05-16,4,None,Staff were helpful,Yes
F0024,B0136,2026-05-24,2,WiFi Issue,Problem was handled but took time,Yes
F0025,B0027,2026-05-22,3,WiFi Issue,Breakfast was good,Maybe
F0026,B0085,2026-05-31,4,None,Facilities need attention,Maybe
F0027,B0087,2026-05-08,4,WiFi Issue,Room was comfortable,No
F0028,B0125,2026-05-11,4,None,Good overall experience,Maybe
F0029,B0069,2026-05-14,4,None,Breakfast was good,Maybe
F0030,B0128,2026-06-09,5,None,Good overall experience,Yes
F0031,B0012,2026-06-07,4,None,Service needs improvement,Maybe
F0032,B0067,2026-06-14,5,None,Breakfast was good,Maybe
F0033,B0133,2026-06-08,5,None,Service needs improvement,Yes
F0034,B0014,2026-06-17,5,Slow Check-in,Service needs improvement,No
F0035,B0020,2026-05-31,5,None,Staff were helpful,Yes
F0036,B0058,2026-06-13,4,Staff Response,Room was comfortable,No
F0037,B0042,2026-06-02,3,Food Quality,Service needs improvement,Yes
F0038,B0035,2026-05-11,3,Staff Response,Would consider staying again,Maybe
F0039,B0125,2026-05-11,3,AC Problem,Room was comfortable,Maybe
F0040,B0107,2026-05-21,5,None,Room was comfortable,Yes
"""

def parse_csv(csv_string):
    lines = csv_string.strip().split('\n')
    headers = lines[0].split(',')
    data = []
    for line in lines[1:]:
        data.append(dict(zip(headers, line.split(','))))
    return data

bookings = parse_csv(bookings_csv)
services = parse_csv(services_csv)
feedback = parse_csv(feedback_csv)


html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Grand Nusantara Hotel - MIS/DSS/ESS Prototype</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://code.jquery.com/jquery-3.7.0.min.js"></script>
    <script src="https://cdn.datatables.net/1.13.6/js/jquery.dataTables.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <link href="https://cdn.datatables.net/1.13.6/css/jquery.dataTables.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    fontFamily: { sans: ['Outfit', 'sans-serif'] },
                    colors: {
                        primary: '#0f172a',
                        secondary: '#1e293b',
                        accent: '#3b82f6',
                        accentHover: '#2563eb',
                        surface: '#ffffff',
                        background: '#f8fafc'
                    }
                }
            }
        }
    </script>
    <style>
        body { background-color: #f8fafc; font-family: 'Outfit', sans-serif; }
        .tab-content { display: none; animation: fadeIn 0.4s ease-out; }
        .tab-content.active { display: block; }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
        
        .nav-link { transition: all 0.3s ease; border-left: 4px solid transparent; }
        .nav-link:hover { background-color: rgba(255, 255, 255, 0.05); border-left-color: #3b82f6; }
        .nav-link.active { background: linear-gradient(90deg, rgba(59,130,246,0.2) 0%, transparent 100%); border-left-color: #3b82f6; color: #60a5fa; font-weight: 600; }
        
        .card { background: white; border-radius: 1rem; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03); padding: 1.5rem; border: 1px solid #e2e8f0; transition: transform 0.2s, box-shadow 0.2s; }
        .card:hover { box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05); }
        
        .glass-header { background: rgba(15, 23, 42, 0.95); backdrop-filter: blur(10px); border-bottom: 1px solid rgba(255,255,255,0.1); }
        
        .kpi-card { position: relative; overflow: hidden; border: none; }
        .kpi-card::before { content: ''; position: absolute; top: 0; left: 0; width: 100%; height: 4px; background: linear-gradient(90deg, #3b82f6, #8b5cf6); }
        
        table.dataTable tbody tr:hover { background-color: #f1f5f9 !important; }
        table.dataTable thead th { background-color: #f8fafc; color: #475569; font-weight: 600; border-bottom: 2px solid #e2e8f0; padding: 12px; text-transform: uppercase; font-size: 0.75rem; }
        
        input[type=range] { accent-color: #3b82f6; }
        
        /* Modal Animation */
        #manual-booking-modal.show { opacity: 1; }
        #manual-booking-modal.show #mb-modal-content { transform: scale(1); }
    </style>
</head>
<body class="text-slate-800 h-screen flex flex-col overflow-hidden">

    <!-- Top Navbar -->
    <header class="glass-header text-white p-4 flex justify-between items-center z-20 shadow-lg">
        <div class="flex items-center space-x-3">
            <div class="w-10 h-10 bg-gradient-to-br from-blue-500 to-indigo-600 rounded-xl flex items-center justify-center shadow-inner">
                <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"></path></svg>
            </div>
            <h1 class="text-2xl font-bold tracking-tight"><span class="text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-indigo-300">Grand Nusantara</span> Hotel</h1>
        </div>
        <div class="text-sm font-medium px-4 py-1.5 rounded-full bg-white/10 border border-white/20">MIS Prototype V2</div>
    </header>

    <div class="flex flex-1 overflow-hidden">
        <!-- Sidebar Navigation -->
        <nav class="w-64 bg-primary text-slate-300 shadow-2xl flex flex-col pt-6 z-10">
            <div class="px-6 mb-4 text-xs font-bold text-slate-500 uppercase tracking-widest">Modules</div>
            <a class="nav-link active px-6 py-4 flex items-center space-x-4 cursor-pointer" onclick="showTab('tps', this)">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2V6zM14 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V6zM4 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2v-2zM14 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2v-2z"></path></svg>
                <span class="tracking-wide">TPS System</span>
            </a>
            <a class="nav-link px-6 py-4 flex items-center space-x-4 cursor-pointer" onclick="showTab('mis', this)">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"></path></svg>
                <span class="tracking-wide">MIS Reports</span>
            </a>
            <a class="nav-link px-6 py-4 flex items-center space-x-4 cursor-pointer" onclick="showTab('dss', this)">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6V4m0 2a2 2 0 100 4m0-4a2 2 0 110 4m-6 8a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4m6 6v10m6-2a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4"></path></svg>
                <span class="tracking-wide">DSS Scenarios</span>
            </a>
            <a class="nav-link px-6 py-4 flex items-center space-x-4 cursor-pointer" onclick="showTab('ess', this)">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path></svg>
                <span class="tracking-wide">ESS Dashboard</span>
            </a>
            <div class="mt-auto p-6">
                <div class="bg-secondary rounded-xl p-4 text-xs text-slate-400 text-center border border-slate-700">
                    Grand Nusantara<br>Integrated System v2.0
                </div>
            </div>
        </nav>

        <!-- Content Area -->
        <main class="flex-1 p-8 overflow-y-auto bg-slate-50 relative">
            
            <!-- Background Decoration -->
            <div class="absolute top-0 right-0 w-96 h-96 bg-blue-400 opacity-5 blur-3xl rounded-full pointer-events-none"></div>
            <div class="absolute bottom-0 left-0 w-96 h-96 bg-indigo-400 opacity-5 blur-3xl rounded-full pointer-events-none"></div>

            <!-- TPS TAB -->
            <div id="tps" class="tab-content active relative z-10">
                <div class="flex flex-col md:flex-row justify-between items-start md:items-end mb-8 gap-4">
                    <div>
                        <h2 class="text-4xl font-extrabold text-slate-800 tracking-tight">Transaction Processing</h2>
                        <p class="text-slate-500 mt-2 text-lg">Raw operational data and daily front-line transactions.</p>
                    </div>
                    <div class="flex flex-wrap items-center gap-3 bg-white p-2 rounded-2xl shadow-sm border border-slate-100">
                        <button onclick="simulateBooking()" class="bg-gradient-to-r from-blue-500 to-indigo-600 text-white px-5 py-2.5 rounded-xl shadow hover:shadow-lg hover:from-blue-600 hover:to-indigo-700 transition-all font-medium text-sm flex items-center gap-2">
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path></svg>
                            Simulate Random
                        </button>
                        <button onclick="openModal()" class="bg-gradient-to-r from-amber-500 to-orange-500 text-white px-5 py-2.5 rounded-xl shadow hover:shadow-lg hover:from-amber-600 hover:to-orange-600 transition-all font-medium text-sm flex items-center gap-2">
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path></svg>
                            Add Manual
                        </button>
                        <div class="w-px h-8 bg-slate-200 mx-1"></div>
                        <select id="dataset-selector" class="bg-slate-50 border-none text-slate-700 text-sm rounded-xl focus:ring-2 focus:ring-blue-500 p-2.5 font-medium cursor-pointer" onchange="switchDataset(this.value)">
                            <option value="bookings">🏨 Hotel Bookings</option>
                            <option value="services">🍽️ Hotel Services</option>
                            <option value="feedback">⭐ Guest Feedback</option>
                        </select>
                    </div>
                </div>

                <div class="card" id="table-bookings">
                    <table id="dt-bookings" class="display" style="width:100%">
                        <thead><tr><th>ID</th><th>Guest Name</th><th>Room No</th><th>Room Type</th><th>Guests</th><th>Rate</th><th>Check In</th><th>Status</th><th>Revenue</th></tr></thead>
                        <tbody></tbody>
                    </table>
                </div>

                <div class="card hidden" id="table-services">
                    <table id="dt-services" class="display" style="width:100%">
                        <thead><tr><th>Service ID</th><th>Booking ID</th><th>Date</th><th>Department</th><th>Item</th><th>Qty</th><th>Amount</th><th>Status</th></tr></thead>
                        <tbody></tbody>
                    </table>
                </div>

                <div class="card hidden" id="table-feedback">
                    <table id="dt-feedback" class="display" style="width:100%">
                        <thead><tr><th>Feedback ID</th><th>Booking ID</th><th>Date</th><th>Rating</th><th>Category</th><th>Comment</th><th>Return?</th></tr></thead>
                        <tbody></tbody>
                    </table>
                </div>
            </div>

            <!-- MIS TAB -->
            <div id="mis" class="tab-content relative z-10">
                <h2 class="text-4xl font-extrabold text-slate-800 tracking-tight mb-2">Management Information</h2>
                <p class="text-slate-500 mb-8 text-lg">Aggregated metrics, KPIs, and performance dashboards.</p>

                <!-- KPI Cards -->
                <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6 mb-8">
                    <div class="card kpi-card shadow-md bg-white">
                        <div class="text-slate-400 text-xs font-bold uppercase tracking-wider mb-1">Room Revenue</div>
                        <div class="text-2xl font-extrabold text-slate-800" id="kpi-room-rev">Rp 0</div>
                    </div>
                    <div class="card kpi-card shadow-md bg-white">
                        <div class="text-slate-400 text-xs font-bold uppercase tracking-wider mb-1">Service Revenue</div>
                        <div class="text-2xl font-extrabold text-slate-800" id="kpi-srv-rev">Rp 0</div>
                    </div>
                    <div class="card kpi-card shadow-md bg-gradient-to-br from-slate-900 to-slate-800 text-white !border-none">
                        <div class="text-slate-400 text-xs font-bold uppercase tracking-wider mb-1">Total Hotel Revenue</div>
                        <div class="text-3xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-emerald-400" id="kpi-tot-rev">Rp 0</div>
                    </div>
                    <div class="card kpi-card shadow-md bg-white">
                        <div class="text-slate-400 text-xs font-bold uppercase tracking-wider mb-1">Avg Guest Rating</div>
                        <div class="text-2xl font-extrabold text-amber-500 flex items-center gap-2">
                            <span id="kpi-rating">0</span>
                            <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20"><path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"></path></svg>
                        </div>
                    </div>
                    <div class="card kpi-card shadow-md bg-white">
                        <div class="text-slate-400 text-xs font-bold uppercase tracking-wider mb-1">Complaint Rate</div>
                        <div class="text-2xl font-extrabold text-rose-500" id="kpi-complaint">0%</div>
                    </div>
                </div>

                <!-- Charts & Tables -->
                <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
                    <div class="card shadow-md">
                        <h3 class="text-lg font-bold text-slate-800 mb-6 flex items-center gap-2">
                            <span class="w-8 h-8 rounded-lg bg-blue-100 text-blue-600 flex items-center justify-center"><svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"></path></svg></span>
                            Revenue by Room Type
                        </h3>
                        <canvas id="chart-revenue-room" height="200"></canvas>
                    </div>
                    <div class="card shadow-md">
                        <h3 class="text-lg font-bold text-slate-800 mb-6 flex items-center gap-2">
                            <span class="w-8 h-8 rounded-lg bg-indigo-100 text-indigo-600 flex items-center justify-center"><svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 3.055A9.001 9.001 0 1020.945 13H11V3.055z"></path><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.488 9H15V3.512A9.025 9.025 0 0120.488 9z"></path></svg></span>
                            Booking by Segment
                        </h3>
                        <div class="flex justify-center"><canvas id="chart-segment" height="200" style="max-height: 250px;"></canvas></div>
                    </div>
                    <div class="card lg:col-span-2 shadow-md">
                        <h3 class="text-lg font-bold text-slate-800 mb-4">Room Type Performance Summary</h3>
                        <div class="overflow-x-auto rounded-xl border border-slate-200">
                            <table class="w-full text-sm text-left text-slate-600">
                                <thead class="text-xs text-slate-700 uppercase bg-slate-50 border-b border-slate-200">
                                    <tr><th class="p-4 font-bold">Room Type</th><th class="p-4 font-bold">Total Bookings</th><th class="p-4 font-bold">Total Nights</th><th class="p-4 font-bold">Total Revenue</th></tr>
                                </thead>
                                <tbody id="summary-table-body" class="divide-y divide-slate-100"></tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>

            <!-- DSS TAB -->
            <div id="dss" class="tab-content relative z-10">
                <h2 class="text-4xl font-extrabold text-slate-800 tracking-tight mb-2">Decision Support System</h2>
                <p class="text-slate-500 mb-8 text-lg">Interactive what-if analysis and forecasting models.</p>

                <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
                    <!-- Scenario 1 -->
                    <div class="card shadow-lg border-t-4 border-t-blue-500">
                        <h3 class="text-2xl font-bold mb-2 text-slate-800">Room Price Optimization</h3>
                        <p class="text-slate-500 mb-6 text-sm">Forecast the net impact of adjusting base room rates against estimated occupancy drops.</p>
                        
                        <div class="mb-5 bg-slate-50 p-4 rounded-xl border border-slate-100">
                            <div class="flex justify-between text-sm font-bold text-slate-700 mb-2">
                                <label>Price Change Adjustment</label>
                                <span id="dss1-price-val" class="text-blue-600 bg-blue-100 px-2 py-0.5 rounded">+10%</span>
                            </div>
                            <input type="range" id="dss1-price" min="-20" max="30" value="10" class="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer" oninput="updateDSS1()">
                        </div>

                        <div class="mb-8 bg-slate-50 p-4 rounded-xl border border-slate-100">
                            <div class="flex justify-between text-sm font-bold text-slate-700 mb-2">
                                <label>Estimated Occupancy Impact</label>
                                <span id="dss1-occ-val" class="text-rose-600 bg-rose-100 px-2 py-0.5 rounded">-5%</span>
                            </div>
                            <input type="range" id="dss1-occ" min="-20" max="10" value="-5" class="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer" oninput="updateDSS1()">
                        </div>

                        <div class="bg-gradient-to-br from-slate-900 to-slate-800 p-6 rounded-2xl shadow-inner text-white">
                            <div class="flex justify-between mb-3 items-center">
                                <span class="text-slate-300 text-sm">Current Room Revenue</span>
                                <span class="font-medium text-lg" id="dss1-current">Rp 0</span>
                            </div>
                            <div class="flex justify-between mb-4 items-center">
                                <span class="text-slate-300 text-sm">Projected Revenue</span>
                                <span class="font-bold text-blue-400 text-xl" id="dss1-projected">Rp 0</span>
                            </div>
                            <div class="w-full h-px bg-white/10 mb-4"></div>
                            <div class="flex justify-between items-center">
                                <span class="text-slate-300 font-medium">Net Financial Impact</span>
                                <span class="font-extrabold text-2xl" id="dss1-diff">Rp 0</span>
                            </div>
                        </div>
                    </div>

                    <!-- Scenario 2 -->
                    <div class="card shadow-lg border-t-4 border-t-emerald-500">
                        <h3 class="text-2xl font-bold mb-2 text-slate-800">Service Promotion Strategy</h3>
                        <p class="text-slate-500 mb-6 text-sm">Simulate offering discounts on hotel services to boost the volume of ancillary transactions.</p>
                        
                        <div class="mb-5 bg-slate-50 p-4 rounded-xl border border-slate-100">
                            <div class="flex justify-between text-sm font-bold text-slate-700 mb-2">
                                <label>Service Discount Offered</label>
                                <span id="dss2-disc-val" class="text-amber-600 bg-amber-100 px-2 py-0.5 rounded">15%</span>
                            </div>
                            <input type="range" id="dss2-disc" min="0" max="50" value="15" class="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer" oninput="updateDSS2()">
                        </div>

                        <div class="mb-8 bg-slate-50 p-4 rounded-xl border border-slate-100">
                            <div class="flex justify-between text-sm font-bold text-slate-700 mb-2">
                                <label>Expected Volume Surge</label>
                                <span id="dss2-vol-val" class="text-emerald-600 bg-emerald-100 px-2 py-0.5 rounded">+25%</span>
                            </div>
                            <input type="range" id="dss2-vol" min="0" max="100" value="25" class="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer" oninput="updateDSS2()">
                        </div>

                        <div class="bg-gradient-to-br from-slate-900 to-slate-800 p-6 rounded-2xl shadow-inner text-white">
                            <div class="flex justify-between mb-3 items-center">
                                <span class="text-slate-300 text-sm">Current Service Revenue</span>
                                <span class="font-medium text-lg" id="dss2-current">Rp 0</span>
                            </div>
                            <div class="flex justify-between mb-4 items-center">
                                <span class="text-slate-300 text-sm">Projected Revenue</span>
                                <span class="font-bold text-emerald-400 text-xl" id="dss2-projected">Rp 0</span>
                            </div>
                            <div class="w-full h-px bg-white/10 mb-4"></div>
                            <div class="flex justify-between items-center">
                                <span class="text-slate-300 font-medium">Net Financial Impact</span>
                                <span class="font-extrabold text-2xl" id="dss2-diff">Rp 0</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- ESS TAB -->
            <div id="ess" class="tab-content relative z-10">
                <h2 class="text-4xl font-extrabold text-slate-800 tracking-tight mb-2">Executive Dashboard</h2>
                <p class="text-slate-500 mb-8 text-lg">High-level insights, strategic recommendations, and final decisions.</p>

                <div class="grid grid-cols-1 lg:grid-cols-3 gap-8 mb-8">
                    <div class="card col-span-2 bg-gradient-to-br from-blue-900 to-indigo-900 text-white shadow-xl border-none">
                        <div class="flex items-center gap-3 mb-4">
                            <span class="w-10 h-10 rounded-full bg-white/10 flex items-center justify-center backdrop-blur-sm"><svg class="w-5 h-5 text-blue-200" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg></span>
                            <h3 class="text-2xl font-bold">Executive Summary</h3>
                        </div>
                        <p class="text-blue-100/90 leading-relaxed text-lg font-light" id="ess-summary">
                            Grand Nusantara Hotel is performing dynamically.
                        </p>
                    </div>
                    <div class="card bg-gradient-to-br from-amber-50 to-orange-50 border border-orange-100 shadow-lg">
                        <div class="flex items-center gap-3 mb-4">
                            <span class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center"><svg class="w-5 h-5 text-orange-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path></svg></span>
                            <h3 class="text-xl font-bold text-orange-900">Key Findings</h3>
                        </div>
                        <ul class="list-disc pl-5 text-orange-800 space-y-3 font-medium" id="ess-findings"></ul>
                    </div>
                </div>

                <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
                    <div class="card shadow-lg bg-white">
                        <h3 class="text-2xl font-bold mb-6 text-slate-800">Strategic Recommendations</h3>
                        <div class="space-y-6">
                            <div class="flex bg-slate-50 p-4 rounded-xl border border-slate-100">
                                <div class="flex-shrink-0 w-10 h-10 rounded-full bg-blue-100 flex items-center justify-center text-blue-600 font-bold text-lg shadow-inner">1</div>
                                <div class="ml-4">
                                    <h4 class="font-bold text-slate-800 text-lg mb-1" id="ess-rec1-title">Pricing Strategy</h4>
                                    <p class="text-sm text-slate-600 leading-relaxed" id="ess-rec1-desc">Evaluating DSS data...</p>
                                </div>
                            </div>
                            <div class="flex bg-slate-50 p-4 rounded-xl border border-slate-100">
                                <div class="flex-shrink-0 w-10 h-10 rounded-full bg-emerald-100 flex items-center justify-center text-emerald-600 font-bold text-lg shadow-inner">2</div>
                                <div class="ml-4">
                                    <h4 class="font-bold text-slate-800 text-lg mb-1" id="ess-rec2-title">Service Promotions</h4>
                                    <p class="text-sm text-slate-600 leading-relaxed" id="ess-rec2-desc">Evaluating DSS data...</p>
                                </div>
                            </div>
                            <div class="flex bg-slate-50 p-4 rounded-xl border border-slate-100">
                                <div class="flex-shrink-0 w-10 h-10 rounded-full bg-purple-100 flex items-center justify-center text-purple-600 font-bold text-lg shadow-inner">3</div>
                                <div class="ml-4">
                                    <h4 class="font-bold text-slate-800 text-lg mb-1" id="ess-rec3-title">Invest in Check-in Efficiency</h4>
                                    <p class="text-sm text-slate-600 leading-relaxed" id="ess-rec3-desc">"Slow check-in" is a recurring complaint. Implementing digital check-in kiosks or mobile check-in will directly improve guest ratings.</p>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="card bg-gradient-to-br from-emerald-500 to-teal-600 border-none shadow-xl flex flex-col justify-center items-center text-center p-10 text-white relative overflow-hidden">
                        <div class="absolute -right-10 -top-10 w-40 h-40 bg-white opacity-10 rounded-full blur-2xl"></div>
                        <div class="absolute -left-10 -bottom-10 w-40 h-40 bg-black opacity-10 rounded-full blur-2xl"></div>
                        
                        <div class="w-20 h-20 bg-white/20 rounded-full flex items-center justify-center mb-6 backdrop-blur-md shadow-inner">
                            <svg class="w-10 h-10 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
                        </div>
                        <h3 class="text-3xl font-extrabold mb-4 tracking-tight">Final Strategic Decision</h3>
                        <div class="w-16 h-1 bg-white/30 rounded-full mb-6"></div>
                        <p class="text-white/90 text-xl font-medium leading-relaxed italic" id="ess-final-decision">
                            "Awaiting analysis..."
                        </p>
                    </div>
                </div>
            </div>

        </main>
    </div>

    <!-- Toast Container -->
    <div id="toast-container" class="fixed bottom-6 right-6 flex flex-col space-y-3 z-50"></div>

    <!-- Add Manual Booking Modal -->
    <div id="manual-booking-modal" class="fixed inset-0 bg-slate-900/60 backdrop-blur-sm hidden flex items-center justify-center z-50 opacity-0 transition-opacity duration-300">
        <div class="bg-white rounded-3xl shadow-2xl p-8 w-full max-w-md transform transition-all scale-95 duration-300" id="mb-modal-content">
            <div class="flex justify-between items-center mb-6">
                <h3 class="text-2xl font-bold text-slate-800">Add Manual Booking</h3>
                <button onclick="closeModal()" class="text-slate-400 hover:text-slate-600 transition-colors"><svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg></button>
            </div>
            <div class="space-y-5">
                <div>
                    <label class="block text-sm font-semibold text-slate-700 mb-1">Guest Name</label>
                    <input type="text" id="mb-name" class="w-full rounded-xl border-slate-200 bg-slate-50 focus:bg-white focus:border-blue-500 focus:ring-2 focus:ring-blue-200 transition-all px-4 py-3 text-sm outline-none" placeholder="e.g. John Doe">
                </div>
                <div>
                    <label class="block text-sm font-semibold text-slate-700 mb-1">Room Type</label>
                    <select id="mb-type" class="w-full rounded-xl border-slate-200 bg-slate-50 focus:bg-white focus:border-blue-500 focus:ring-2 focus:ring-blue-200 transition-all px-4 py-3 text-sm outline-none">
                        <option value="Standard">Standard</option>
                        <option value="Superior">Superior</option>
                        <option value="Deluxe">Deluxe</option>
                        <option value="Suite">Suite</option>
                        <option value="Family">Family</option>
                    </select>
                </div>
                <div class="grid grid-cols-2 gap-4">
                    <div>
                        <label class="block text-sm font-semibold text-slate-700 mb-1">Rate (Rp)</label>
                        <input type="number" id="mb-rate" class="w-full rounded-xl border-slate-200 bg-slate-50 focus:bg-white focus:border-blue-500 focus:ring-2 focus:ring-blue-200 transition-all px-4 py-3 text-sm outline-none" value="850000">
                    </div>
                    <div>
                        <label class="block text-sm font-semibold text-slate-700 mb-1">Guests</label>
                        <input type="number" id="mb-guests" class="w-full rounded-xl border-slate-200 bg-slate-50 focus:bg-white focus:border-blue-500 focus:ring-2 focus:ring-blue-200 transition-all px-4 py-3 text-sm outline-none" value="2">
                    </div>
                </div>
            </div>
            <div class="mt-8 flex justify-end space-x-3">
                <button onclick="closeModal()" class="px-5 py-2.5 bg-slate-100 text-slate-700 rounded-xl hover:bg-slate-200 transition-colors font-semibold text-sm">Cancel</button>
                <button onclick="submitManualBooking()" class="px-5 py-2.5 bg-gradient-to-r from-blue-500 to-indigo-600 text-white rounded-xl hover:from-blue-600 hover:to-indigo-700 shadow-md hover:shadow-lg transition-all font-semibold text-sm">Save & Execute</button>
            </div>
        </div>
    </div>
    
    <script>
        // Data injected from Python
        const bookingsData = JSON.parse('__BOOKINGS__');
        const servicesData = JSON.parse('__SERVICES__');
        const feedbackData = JSON.parse('__FEEDBACK__');

        // Format Currency
        const formatter = new Intl.NumberFormat('id-ID', {
            style: 'currency',
            currency: 'IDR',
            minimumFractionDigits: 0
        });

        // Globals for MIS/DSS
        let totalRoomRevenue = 0;
        let totalServiceRevenue = 0;
        let chartRoomRev = null;
        let chartSegment = null;
        let dss1DiffVal = 0;
        let dss2DiffVal = 0;
        let topRoomType = "Standard";
        let totalRevenueNumber = 0;

        $(document).ready(function() {
            // Init DataTables
            $('#dt-bookings').DataTable({
                data: bookingsData,
                columns: [
                    { data: 'booking_id' },
                    { data: 'guest_name' },
                    { data: 'room_no' },
                    { data: 'room_type' },
                    { data: 'guests' },
                    { data: 'room_rate', render: $.fn.dataTable.render.number(',', '.', 0, 'Rp ') },
                    { data: 'check_in' },
                    { data: 'booking_status' },
                    { data: 'room_revenue', render: $.fn.dataTable.render.number(',', '.', 0, 'Rp ') }
                ],
                order: [[0, 'desc']],
                pageLength: 5
            });

            $('#dt-services').DataTable({
                data: servicesData,
                columns: [
                    { data: 'service_id' },
                    { data: 'booking_id' },
                    { data: 'date' },
                    { data: 'department' },
                    { data: 'item' },
                    { data: 'quantity' },
                    { data: 'total_amount', render: $.fn.dataTable.render.number(',', '.', 0, 'Rp ') },
                    { data: 'status' }
                ],
                pageLength: 5
            });

            $('#dt-feedback').DataTable({
                data: feedbackData,
                columns: [
                    { data: 'feedback_id' },
                    { data: 'booking_id' },
                    { data: 'date' },
                    { data: 'rating' },
                    { data: 'complaint_category' },
                    { data: 'comments' },
                    { data: 'likely_to_return' }
                ],
                pageLength: 5
            });

            // Initial MIS Calculation
            calculateMIS();
        });

        function openModal() {
            const modal = $('#manual-booking-modal');
            modal.removeClass('hidden');
            setTimeout(() => { modal.addClass('opacity-100 show').removeClass('opacity-0'); }, 10);
        }

        function closeModal() {
            const modal = $('#manual-booking-modal');
            modal.removeClass('opacity-100 show').addClass('opacity-0');
            setTimeout(() => { modal.addClass('hidden'); }, 300);
        }

        function submitManualBooking() {
            const name = $('#mb-name').val() || "Manual Guest";
            const type = $('#mb-type').val();
            const rate = parseInt($('#mb-rate').val() || 0);
            const guests = parseInt($('#mb-guests').val() || 1);
            
            closeModal();

            const newId = "B" + Math.floor(Math.random() * 10000).toString().padStart(4, '0');
            const newBooking = {
                booking_id: newId,
                guest_name: name,
                room_no: Math.floor(Math.random() * 300) + 100,
                room_type: type,
                guests: guests,
                room_rate: rate,
                check_in: "2026-06-20",
                booking_status: "Completed",
                room_revenue: rate,
                segment: "Corporate",
                nights: 1
            };
            
            bookingsData.unshift(newBooking);
            
            const table = $('#dt-bookings').DataTable();
            table.clear();
            table.rows.add(bookingsData);
            table.draw(false);
            
            calculateMIS();

            // Visual Data Flow Demonstration
            showToast(`Manual booking for ${name} recorded. Sending to MIS...`, "tps", 3000);
            
            setTimeout(() => {
                showTab('mis', $('.nav-link')[1]);
                showToast("Data aggregated. KPI & Charts updated. Forwarding to DSS...", "mis", 3000);
                
                setTimeout(() => {
                    showTab('dss', $('.nav-link')[2]);
                    showToast("Running what-if scenarios with new manual data. Sending to ESS...", "dss", 3000);
                    
                    setTimeout(() => {
                        showTab('ess', $('.nav-link')[3]);
                        showToast("Strategic recommendations generated dynamically!", "ess", 5000);
                    }, 2500);
                }, 2500);
            }, 2000);
        }

        function simulateBooking() {
            const newId = "B" + Math.floor(Math.random() * 10000).toString().padStart(4, '0');
            const rev = Math.floor(Math.random() * 1000000) + 500000;
            const roomTypes = ["Standard", "Superior", "Deluxe", "Suite", "Family"];
            const rType = roomTypes[Math.floor(Math.random() * roomTypes.length)];

            const newBooking = {
                booking_id: newId,
                guest_name: "Simulated Guest",
                room_no: Math.floor(Math.random() * 300) + 100,
                room_type: rType,
                guests: Math.floor(Math.random() * 4) + 1,
                room_rate: rev,
                check_in: "2026-06-20",
                booking_status: "Completed",
                room_revenue: rev,
                segment: "Tourist",
                nights: 1
            };
            bookingsData.unshift(newBooking);
            
            const table = $('#dt-bookings').DataTable();
            table.clear();
            table.rows.add(bookingsData);
            table.draw(false);
            
            calculateMIS();

            // Visual Data Flow Demonstration
            showToast("New transaction recorded. Sending data to MIS...", "tps", 3000);
            
            setTimeout(() => {
                showTab('mis', $('.nav-link')[1]);
                showToast("Data aggregated. KPI & Charts updated. Forwarding to DSS...", "mis", 3000);
                
                setTimeout(() => {
                    showTab('dss', $('.nav-link')[2]);
                    showToast("Running what-if scenarios with new data. Sending to ESS...", "dss", 3000);
                    
                    setTimeout(() => {
                        showTab('ess', $('.nav-link')[3]);
                        showToast("Strategic recommendations generated dynamically!", "ess", 5000);
                    }, 2500);
                }, 2500);
            }, 2000);
        }

        function showToast(message, type, delay) {
            const toast = document.createElement('div');
            let bgClass = "bg-gray-800";
            if(type === 'tps') bgClass = "bg-slate-800";
            if(type === 'mis') bgClass = "bg-orange-600";
            if(type === 'dss') bgClass = "bg-blue-600";
            if(type === 'ess') bgClass = "bg-emerald-600";
            
            toast.className = `${bgClass} text-white px-6 py-4 rounded-xl shadow-2xl transform transition-all duration-500 translate-x-full opacity-0 flex flex-col w-80 border-l-4 border-white font-medium`;
            toast.innerHTML = `<span class="font-bold uppercase tracking-wider mb-1 text-xs opacity-80">${type} Message</span><span class="text-sm">${message}</span>`;
            
            document.getElementById('toast-container').appendChild(toast);
            
            setTimeout(() => {
                toast.classList.remove('translate-x-full', 'opacity-0');
            }, 10);
            
            setTimeout(() => {
                toast.classList.add('translate-x-full', 'opacity-0');
                setTimeout(() => toast.remove(), 500);
            }, delay);
        }

        function switchDataset(val) {
            $('.card[id^="table-"]').addClass('hidden');
            $('#table-' + val).removeClass('hidden');
        }

        function showTab(tabId, el) {
            $('.tab-content').removeClass('active');
            $('#' + tabId).addClass('active');
            
            $('.nav-link').removeClass('active bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg');
            $(el).addClass('active bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-lg');
        }

        function calculateMIS() {
            // Revenue calc
            totalRoomRevenue = bookingsData.filter(b => b.booking_status === 'Completed').reduce((sum, b) => sum + parseInt(b.room_revenue), 0);
            totalServiceRevenue = servicesData.reduce((sum, s) => sum + parseInt(s.total_amount), 0);
            
            $('#kpi-room-rev').text(formatter.format(totalRoomRevenue));
            $('#kpi-srv-rev').text(formatter.format(totalServiceRevenue));
            $('#kpi-tot-rev').text(formatter.format(totalRoomRevenue + totalServiceRevenue));

            // Rating & Complaints
            let totalRating = 0;
            let complaints = 0;
            feedbackData.forEach(f => {
                totalRating += parseInt(f.rating);
                if(f.complaint_category !== 'None') complaints++;
            });
            
            const avgRating = (totalRating / feedbackData.length).toFixed(1);
            const complaintRate = ((complaints / feedbackData.length) * 100).toFixed(1);
            
            $('#kpi-rating').text(avgRating + ' / 5');
            $('#kpi-complaint').text(complaintRate + '%');

            // Charts & Summaries
            let roomRevData = {};
            let segmentData = {};
            let roomStats = {};

            bookingsData.filter(b => b.booking_status === 'Completed').forEach(b => {
                // Room Type
                if(!roomRevData[b.room_type]) {
                    roomRevData[b.room_type] = 0;
                    roomStats[b.room_type] = { bookings: 0, nights: 0, rev: 0 };
                }
                let rev = parseInt(b.room_revenue);
                roomRevData[b.room_type] += rev;
                
                roomStats[b.room_type].bookings++;
                roomStats[b.room_type].nights += parseInt(b.nights);
                roomStats[b.room_type].rev += rev;

                // Segment
                if(!segmentData[b.segment]) segmentData[b.segment] = 0;
                segmentData[b.segment]++;
            });

            // Find top room type
            let maxRev = 0;
            let topType = "";
            for(let rt in roomRevData) {
                if(roomRevData[rt] > maxRev) {
                    maxRev = roomRevData[rt];
                    topType = rt;
                }
            }
            topRoomType = topType;
            totalRevenueNumber = totalRoomRevenue + totalServiceRevenue;

            // Render Chart 1
            if(chartRoomRev) chartRoomRev.destroy();
            chartRoomRev = new Chart(document.getElementById('chart-revenue-room'), {
                type: 'bar',
                data: {
                    labels: Object.keys(roomRevData),
                    datasets: [{
                        label: 'Revenue (Rp)',
                        data: Object.values(roomRevData),
                        backgroundColor: '#3b82f6',
                        borderRadius: 8
                    }]
                }
            });

            // Render Chart 2
            if(chartSegment) chartSegment.destroy();
            chartSegment = new Chart(document.getElementById('chart-segment'), {
                type: 'doughnut',
                data: {
                    labels: Object.keys(segmentData),
                    datasets: [{
                        data: Object.values(segmentData),
                        backgroundColor: ['#3b82f6', '#10b981', '#f59e0b', '#8b5cf6', '#ef4444'],
                        borderWidth: 0
                    }]
                },
                options: { cutout: '75%' }
            });

            // Call updateDSS after MIS updates
            updateDSS1();
            updateDSS2();

            // Render Summary Table
            let tbody = '';
            for(let rt in roomStats) {
                tbody += `<tr>
                    <td class="p-4 border-b font-semibold text-slate-800">${rt}</td>
                    <td class="p-4 border-b font-medium">${roomStats[rt].bookings}</td>
                    <td class="p-4 border-b font-medium">${roomStats[rt].nights}</td>
                    <td class="p-4 border-b font-bold text-blue-600">${formatter.format(roomStats[rt].rev)}</td>
                </tr>`;
            }
            $('#summary-table-body').html(tbody);
        }

        // DSS Logic
        function updateDSS1() {
            const priceChange = parseInt($('#dss1-price').val()) / 100;
            const occImpact = parseInt($('#dss1-occ').val()) / 100;
            
            $('#dss1-price-val').text((priceChange > 0 ? '+' : '') + (priceChange*100) + '%');
            $('#dss1-occ-val').text((occImpact > 0 ? '+' : '') + (occImpact*100) + '%');

            const newRev = totalRoomRevenue * (1 + priceChange) * (1 + occImpact);
            const diff = newRev - totalRoomRevenue;

            $('#dss1-current').text(formatter.format(totalRoomRevenue));
            $('#dss1-projected').text(formatter.format(newRev));
            
            let diffEl = $('#dss1-diff');
            diffEl.text((diff > 0 ? '+' : '') + formatter.format(diff));
            diffEl.removeClass('text-emerald-400 text-rose-400').addClass(diff >= 0 ? 'text-emerald-400' : 'text-rose-400');
            
            dss1DiffVal = diff;
            updateESS();
        }

        function updateDSS2() {
            const disc = parseInt($('#dss2-disc').val()) / 100;
            const vol = parseInt($('#dss2-vol').val()) / 100;
            
            $('#dss2-disc-val').text((disc*100) + '%');
            $('#dss2-vol-val').text('+' + (vol*100) + '%');

            const newRev = totalServiceRevenue * (1 - disc) * (1 + vol);
            const diff = newRev - totalServiceRevenue;

            $('#dss2-current').text(formatter.format(totalServiceRevenue));
            $('#dss2-projected').text(formatter.format(newRev));
            
            let diffEl = $('#dss2-diff');
            diffEl.text((diff > 0 ? '+' : '') + formatter.format(diff));
            diffEl.removeClass('text-emerald-400 text-rose-400').addClass(diff >= 0 ? 'text-emerald-400' : 'text-rose-400');
            
            dss2DiffVal = diff;
            updateESS();
        }

        function updateESS() {
            // Update Summary & Findings
            $('#ess-summary').html(`Grand Nusantara Hotel is performing dynamically, with a current total projected revenue of <strong class="text-white">${formatter.format(totalRevenueNumber)}</strong>. Our MIS data indicates that <strong class="text-white">${topRoomType}</strong> rooms are the primary revenue drivers. However, operational bottlenecks still affect guest ratings. We must leverage our DSS to optimize pricing and service promotions.`);
            
            $('#ess-findings').html(`
                <li><strong class="text-orange-900">${topRoomType}</strong> rooms drive the majority of room revenue.</li>
                <li>Average rating is satisfactory but heavily impacted by service delays.</li>
                <li>A notable percentage of guests indicate they might not return due to these issues.</li>
            `);

            // DSS 1 Logic
            if(dss1DiffVal > 0) {
                $('#ess-rec1-title').text("Increase room prices.");
                $('#ess-rec1-desc').text(`DSS analysis shows that a price change yields a positive net gain of ${formatter.format(dss1DiffVal)}. We recommend proceeding with the price adjustment.`);
            } else {
                $('#ess-rec1-title').text("Do NOT blindly increase room prices.");
                $('#ess-rec1-desc').text(`DSS analysis shows a net loss of ${formatter.format(Math.abs(dss1DiffVal))} due to occupancy drop. Keep current prices.`);
            }

            // DSS 2 Logic
            if(dss2DiffVal > 0) {
                $('#ess-rec2-title').text("Launch Service Promotions.");
                $('#ess-rec2-desc').text(`Offering discounts on services increases volume and adds a net profit of ${formatter.format(dss2DiffVal)}.`);
            } else {
                $('#ess-rec2-title').text("Avoid deep Service Discounts.");
                $('#ess-rec2-desc').text(`The expected volume increase does not cover the discount margin, resulting in a loss of ${formatter.format(Math.abs(dss2DiffVal))}.`);
            }

            // Final Decision Logic based on both
            if(dss1DiffVal > 0 && dss2DiffVal > 0) {
                $('#ess-final-decision').html(`"Move forward with <strong>both Room Price Increases and Service Promotions</strong> to maximize revenue based on positive DSS projections."`);
            } else if (dss1DiffVal > 0) {
                $('#ess-final-decision').html(`"Implement <strong>Room Price Increases</strong>, but hold off on service discounts as they hurt margins."`);
            } else if (dss2DiffVal > 0) {
                $('#ess-final-decision').html(`"Maintain current room rates, but launch aggressive <strong>Service Promotions</strong> to capture additional revenue."`);
            } else {
                $('#ess-final-decision').html(`"Maintain current pricing and discounts. Focus entirely on <strong>Operational Efficiency and Quality</strong> to improve margins naturally."`);
            }
        }

    </script>
</body>
</html>'''

html = html.replace('__BOOKINGS__', json.dumps(bookings))
html = html.replace('__SERVICES__', json.dumps(services))
html = html.replace('__FEEDBACK__', json.dumps(feedback))

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Generated index.html successfully.")
