"""Kamus penyeragaman nilai."""

PLATFORM = {
    "Tiktok": "TikTok", "tiktok": "TikTok", "Youtube": "YouTube", "youtube": "YouTube",
    "instagram": "Instagram",
}

GENDER = {
    "Wanita": "Female", "F": "Female", "female": "Female", "Perempuan": "Female",
    "Laki-laki": "Male", "M": "Male", "Pria": "Male", "male": "Male",
}

CUSTOMER_CITY = {
    " jakarta ": "Jakarta", "JKT": "Jakarta", "Jakarta Selatan": "Jakarta",
    "BDG": "Bandung", "Kota Bandung": "Bandung", "bandung": "Bandung",
    "SBY": "Surabaya", "surabaya": "Surabaya",
    "Jogja": "Yogyakarta", "DIY": "Yogyakarta",
}

PROVINCE = {
    " dki jakarta ": "DKI Jakarta", "DKI JKT": "DKI Jakarta", "Jakarta": "DKI Jakarta",
    "Central Java": "Jawa Tengah", "Jateng": "Jawa Tengah",
    "East Java": "Jawa Timur", "Jatim": "Jawa Timur",
    "West Java": "Jawa Barat", "Jabar": "Jawa Barat",
    "DI Yogyakarta": "Yogyakarta", "DIY": "Yogyakarta",
}

SHIPPING_CITY = {
    "DKI Jakarta": "Jakarta", "Jakarta Selatan": "Jakarta", "JKT": "Jakarta", "jakarta": "Jakarta",
    "SBY": "Surabaya", "surabaya": "Surabaya",
    "bandung": "Bandung", "BDG": "Bandung", "Kota Bandung": "Bandung",
    "Jogja": "Yogyakarta", "DIY": "Yogyakarta",
}

WEB_CITY = {
    "jakarta": "Jakarta", "jkt": "Jakarta", "dki jakarta": "Jakarta", "jakarta selatan": "Jakarta",
    "surabaya": "Surabaya", "sby": "Surabaya",
    "bandung": "Bandung", "bdg": "Bandung", "kota bandung": "Bandung",
    "yogyakarta": "Yogyakarta", "diy": "Yogyakarta", "jogja": "Yogyakarta",
}

DEVICE = {
    "mobile": "Mobile", "Mobile": "Mobile", "MOBILE": "Mobile", "Smartphone": "Mobile",
    "Android Phone": "Mobile", "iPhone": "Mobile",
    "Desktop": "Desktop", "PC": "Desktop", "Laptop": "Desktop",
}

ORDER_STATUS = {
    "completed": "Completed", "success": "Completed", "paid": "Completed", "complete": "Completed",
    "cancelled": "Cancelled", "cancel": "Cancelled", "canceled": "Cancelled",
    "failed": "Failed", "payment failed": "Failed",
    "pending": "Pending",
}

REFUND_STATUS = {
    "no refund": "No Refund", "no": "No Refund", "nan": "No Refund",
    "refunded": "Refunded", "refund": "Refunded",
    "partial refund": "Partial Refund",
}

TARGET_AUDIENCE = {
    "Discount seekers": "Discount Seeker",
    "Marketplace deal hunters": "Marketplace Deal Hunter",
}

# channel_id: (nama resmi, variasi utm_source)
CHANNELS = {
    "CH001": ("Meta Ads (Facebook/Instagram)",
              ["meta_ads", "facebook_ads", "fb_ads", "facebook_instagram_ads"]),
    "CH002": ("Google Ads", ["google_ads", "google_search"]),
    "CH003": ("TikTok Ads", ["tiktok_ads", "tiktok_paid"]),
    "CH004": ("Instagram Organic", ["instagram_organic", "ig_organic"]),
    "CH005": ("TikTok Organic", ["tiktok_organic"]),
    "CH006": ("Email Marketing", ["email", "email_marketing", "newsletter"]),
    "CH007": ("WhatsApp Broadcast", ["whatsapp_broadcast", "wa_blast"]),
    "CH008": ("Organic Search (SEO)", ["seo", "organic_search"]),
    "CH009": ("Affiliate/Partner", ["affiliate", "partner"]),
    "CH010": ("KOL/Influencer", ["kol", "influencer"]),
    "CH011": ("Marketplace Ads", ["shopee_ads", "tokopedia_ads", "marketplace_ads"]),
    "CH012": ("Direct", ["direct", "(direct)"]),
}
CHANNEL_NAME = {channel_id: name for channel_id, (name, _) in CHANNELS.items()}
SOURCE_TO_CHANNEL = {
    source: channel_id for channel_id, (_, sources) in CHANNELS.items() for source in sources
}
