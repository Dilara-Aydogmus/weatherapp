package com.example.android_app

import android.app.Activity
import android.os.Bundle
import android.widget.TextView

class MainActivity : Activity () {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val titleTextView = TextView(this)
        titleTextView.text = "Hava Durumuna Göre Kıyafet Önerisi"
        titleTextView.textSize = 24f
        titleTextView.setPadding(32,32,32,32)
        setContentView(titleTextView)
    }
}