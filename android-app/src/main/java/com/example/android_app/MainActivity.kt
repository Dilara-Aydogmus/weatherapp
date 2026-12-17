package com.example.android_app

import android.app.Activity
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView

import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder

import android.util.Log
private const val BACKEND_BASE_URL = "http://10.0.2.2:8000"
class MainActivity : Activity () {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val pageLayout = LinearLayout(this)
        pageLayout.orientation = LinearLayout.VERTICAL
        pageLayout.setPadding(32, 32, 32, 32)

        val titleTextView = TextView(this)
        titleTextView.text = "Hava Durumuna Göre Kıyafet Önerisi"
        titleTextView.textSize = 24f


        val cityInput = EditText(this)
        cityInput.hint = "Şehir adı"

        val searchButton = Button(this)
        searchButton.text = "Şehir ara"

        val resultTextView = TextView(this)
        resultTextView.text = "Arama sonucu "

        searchButton.setOnClickListener {
            val cityName = cityInput.text.toString().trim()

            if (cityName.length < 2) {
                resultTextView.text = "En az iki harf yaz."
            } else {
                resultTextView.text = "Şehir aranıyor"
                searchCityOnBackend(cityName, resultTextView)
            }
        }

        pageLayout.addView(titleTextView)
        pageLayout.addView(cityInput)
        pageLayout.addView(searchButton)
        pageLayout.addView(resultTextView)

        setContentView(pageLayout)

    }

    private fun searchCityOnBackend(cityName: String, resultTextView: TextView,){
        val encodedCityName = URLEncoder.encode(cityName, "UTF-8")
        val requestAddress = "$BACKEND_BASE_URL/api/locations/search?city_name=$encodedCityName"
        val backgroundSearchThread = Thread {
            var resultMessage: String

            try{
                val requestUrl = URL(requestAddress)
                val connection = requestUrl.openConnection() as HttpURLConnection

                try{
                    connection.requestMethod = "GET"
                    connection.connectTimeout = 10_000
                    connection.readTimeout = 10_000

                    val responseCode = connection.responseCode
                    if (responseCode != HttpURLConnection.HTTP_OK){
                        throw Exception("Sunucu hata kodu: $responseCode")
                    }

                    val inputStream = connection.inputStream
                    val bufferedReader = inputStream.bufferedReader()
                    val responseBuilder = StringBuilder()

                    var currentLine: String? = bufferedReader.readLine()

                    while (currentLine != null){
                        responseBuilder.append(currentLine)
                        currentLine = bufferedReader.readLine()
                    }
                    bufferedReader.close()

                    val responseText = responseBuilder.toString()
                    val responseObject = JSONObject(responseText)
                    val resultsArray = responseObject.getJSONArray("results")
                    val locationNames = ArrayList<String>()

                    for (index in 0 until resultsArray.length()){
                        val locationObject = resultsArray.getJSONObject(index)
                        val locationName = locationObject.optString("name")
                        val countryName = locationObject.optString("country")
                        val formattedLocation = "$locationName, $countryName"

                        locationNames.add(formattedLocation)
                    }

                    if (locationNames.isEmpty()){
                        resultMessage = "Şehir bulunamadı"

                    } else {
                        val namesBuilder = StringBuilder()

                        for (index in locationNames.indices) {
                            namesBuilder.append(locationNames[index])
                            if(index < locationNames.lastIndex){
                                namesBuilder.append("\n")
                            }
                        }

                        resultMessage = namesBuilder.toString()
                    }
                } finally {
                    connection.disconnect()
                }
            }


            catch(exception: Exception){
                Log.e("CitySearch", "Şehir araması başarısız", exception,)

                resultMessage="Şehir aranamadı"
            }

            runOnUiThread { resultTextView.text = resultMessage }
        }

        backgroundSearchThread.start()
    }

}