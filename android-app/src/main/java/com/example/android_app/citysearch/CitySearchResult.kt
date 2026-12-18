package com.example.android_app.citysearch

data class CitySearchResult(
    val name: String?,
    val country: String?,
    val administrativeArea: String?,
    val latitude: Double,
    val longitude: Double,
    val timezone: String?,
)
