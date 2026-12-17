# Keep all app, JNI bridge, and Shizuku classes intact (no obfuscation).
# R8 only tree-shakes unused third-party library classes (e.g., ~7,500 unused material-icons-extended vectors).
-dontobfuscate

-keep class com.uniroot.** { *; }
-keep class df.root.** { *; }
-keep class rikka.shizuku.** { *; }
-keep class moe.shizuku.** { *; }

-keepclasseswithmembernames class * {
    native <methods>;
}

-dontwarn java.lang.invoke.StringConcatFactory
