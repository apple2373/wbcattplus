Results of cell structure-aware recognition model using ground-truth segmentation maps, reported in Section 6 of the main paper. 

| Backbone   | Aggregation      | Attribute Name    | Attribute Value      | Precision   | Recall      | F-measure   |
|:-----------|:-----------------|:------------------|:---------------------|:------------|:------------|:------------|
| VGG16      | Attention        | Cell Size         | Big                  | 84.81±1.63  | 88.85±2.37  | 86.75±0.33  |
| VGG16      | Average Pooling  | Cell Size         | Big                  | 86.02±1.64  | 86.78±2.05  | 86.37±0.23  |
| VGG16      | Concatenation    | Cell Size         | Big                  | 86.45±3.15  | 85.02±5.17  | 85.57±1.21  |
| VGG16      | Max Pooling      | Cell Size         | Big                  | 85.49±0.75  | 88.15±1.60  | 86.78±0.41  |
| VGG16      | Weighted Average | Cell Size         | Big                  | 85.09±2.10  | 87.83±3.94  | 86.36±0.89  |
| VGG16      | Attention        | Cell Size         | Small                | 85.63±2.13  | 80.48±2.91  | 82.91±0.54  |
| VGG16      | Average Pooling  | Cell Size         | Small                | 83.73±1.72  | 82.70±2.77  | 83.17±0.61  |
| VGG16      | Concatenation    | Cell Size         | Small                | 82.35±4.00  | 83.39±5.22  | 82.67±0.60  |
| VGG16      | Max Pooling      | Cell Size         | Small                | 84.98±1.48  | 81.70±1.41  | 83.29±0.08  |
| VGG16      | Weighted Average | Cell Size         | Small                | 84.75±3.50  | 81.03±3.87  | 82.72±0.38  |
| VGG16      | Attention        | Cell Shape        | Irregular            | 84.07±2.97  | 90.95±1.23  | 87.34±1.12  |
| VGG16      | Average Pooling  | Cell Shape        | Irregular            | 86.33±1.66  | 88.10±1.68  | 87.18±0.43  |
| VGG16      | Concatenation    | Cell Shape        | Irregular            | 87.53±5.55  | 87.05±4.56  | 87.06±0.65  |
| VGG16      | Max Pooling      | Cell Shape        | Irregular            | 88.91±0.47  | 87.00±1.62  | 87.94±0.71  |
| VGG16      | Weighted Average | Cell Shape        | Irregular            | 87.30±2.61  | 89.00±1.32  | 88.11±0.81  |
| VGG16      | Attention        | Cell Shape        | Round                | 97.30±0.33  | 94.93±1.21  | 96.09±0.48  |
| VGG16      | Average Pooling  | Cell Shape        | Round                | 96.51±0.45  | 95.91±0.64  | 96.21±0.16  |
| VGG16      | Concatenation    | Cell Shape        | Round                | 96.25±1.22  | 96.21±2.17  | 96.21±0.49  |
| VGG16      | Max Pooling      | Cell Shape        | Round                | 96.23±0.45  | 96.83±0.19  | 96.53±0.16  |
| VGG16      | Weighted Average | Cell Shape        | Round                | 96.77±0.35  | 96.19±0.96  | 96.48±0.34  |
| VGG16      | Attention        | Nucleus Shape     | Irregular            | 64.46±1.42  | 65.03±7.00  | 64.56±3.16  |
| VGG16      | Average Pooling  | Nucleus Shape     | Irregular            | 62.49±1.68  | 65.15±5.18  | 63.75±3.31  |
| VGG16      | Concatenation    | Nucleus Shape     | Irregular            | 66.44±2.29  | 63.64±5.78  | 64.82±2.09  |
| VGG16      | Max Pooling      | Nucleus Shape     | Irregular            | 64.90±1.11  | 67.93±5.12  | 66.27±1.85  |
| VGG16      | Weighted Average | Nucleus Shape     | Irregular            | 60.67±1.66  | 74.12±6.91  | 66.53±1.97  |
| VGG16      | Attention        | Nucleus Shape     | Segmented-Bilobed    | 83.06±4.84  | 77.58±6.85  | 79.90±1.22  |
| VGG16      | Average Pooling  | Nucleus Shape     | Segmented-Bilobed    | 78.81±1.21  | 82.25±0.57  | 80.49±0.87  |
| VGG16      | Concatenation    | Nucleus Shape     | Segmented-Bilobed    | 76.51±2.80  | 80.82±4.84  | 78.50±2.26  |
| VGG16      | Max Pooling      | Nucleus Shape     | Segmented-Bilobed    | 82.84±1.73  | 77.18±1.24  | 79.90±0.84  |
| VGG16      | Weighted Average | Nucleus Shape     | Segmented-Bilobed    | 80.99±1.63  | 79.16±1.17  | 80.06±1.29  |
| VGG16      | Attention        | Nucleus Shape     | Segmented-Multilobed | 75.24±5.04  | 75.36±6.11  | 74.99±1.10  |
| VGG16      | Average Pooling  | Nucleus Shape     | Segmented-Multilobed | 81.23±4.27  | 64.35±7.19  | 71.45±2.85  |
| VGG16      | Concatenation    | Nucleus Shape     | Segmented-Multilobed | 75.24±13.37 | 69.38±16.37 | 69.75±4.56  |
| VGG16      | Max Pooling      | Nucleus Shape     | Segmented-Multilobed | 72.82±4.35  | 76.63±2.56  | 74.56±1.37  |
| VGG16      | Weighted Average | Nucleus Shape     | Segmented-Multilobed | 75.94±0.99  | 72.73±0.58  | 74.30±0.73  |
| VGG16      | Attention        | Nucleus Shape     | Unsegmented-Band     | 82.71±3.43  | 89.38±4.12  | 85.79±0.63  |
| VGG16      | Average Pooling  | Nucleus Shape     | Unsegmented-Band     | 86.53±3.87  | 87.65±3.90  | 86.95±0.05  |
| VGG16      | Concatenation    | Nucleus Shape     | Unsegmented-Band     | 87.31±1.56  | 84.31±4.77  | 85.69±1.78  |
| VGG16      | Max Pooling      | Nucleus Shape     | Unsegmented-Band     | 84.50±3.14  | 87.82±2.90  | 86.05±0.99  |
| VGG16      | Weighted Average | Nucleus Shape     | Unsegmented-Band     | 87.42±1.70  | 86.30±1.75  | 86.83±0.11  |
| VGG16      | Attention        | Nucleus Shape     | Unsegmented-Indented | 89.02±2.98  | 82.03±4.53  | 85.26±1.30  |
| VGG16      | Average Pooling  | Nucleus Shape     | Unsegmented-Indented | 83.21±1.89  | 85.70±0.88  | 84.42±0.67  |
| VGG16      | Concatenation    | Nucleus Shape     | Unsegmented-Indented | 85.12±0.32  | 84.40±1.73  | 84.75±0.91  |
| VGG16      | Max Pooling      | Nucleus Shape     | Unsegmented-Indented | 84.21±3.13  | 85.63±1.28  | 84.87±1.21  |
| VGG16      | Weighted Average | Nucleus Shape     | Unsegmented-Indented | 87.36±1.87  | 82.42±2.44  | 84.77±0.65  |
| VGG16      | Attention        | Nucleus Shape     | Unsegmented-Round    | 86.63±3.54  | 91.15±3.21  | 88.74±0.88  |
| VGG16      | Average Pooling  | Nucleus Shape     | Unsegmented-Round    | 87.99±0.90  | 90.38±1.49  | 89.16±0.73  |
| VGG16      | Concatenation    | Nucleus Shape     | Unsegmented-Round    | 88.86±3.04  | 88.31±2.94  | 88.50±0.28  |
| VGG16      | Max Pooling      | Nucleus Shape     | Unsegmented-Round    | 91.59±1.79  | 87.21±3.49  | 89.29±1.24  |
| VGG16      | Weighted Average | Nucleus Shape     | Unsegmented-Round    | 87.74±1.88  | 91.26±0.97  | 89.45±1.25  |
| VGG16      | Attention        | NC Ratio          | High                 | 94.00±0.98  | 94.67±0.65  | 94.33±0.71  |
| VGG16      | Average Pooling  | NC Ratio          | High                 | 94.68±2.84  | 93.16±1.40  | 93.88±0.89  |
| VGG16      | Concatenation    | NC Ratio          | High                 | 95.52±2.11  | 93.42±1.56  | 94.43±0.58  |
| VGG16      | Max Pooling      | NC Ratio          | High                 | 92.45±1.72  | 95.38±0.71  | 93.88±0.59  |
| VGG16      | Weighted Average | NC Ratio          | High                 | 94.99±1.36  | 93.87±1.37  | 94.41±0.18  |
| VGG16      | Attention        | NC Ratio          | Low                  | 99.27±0.09  | 99.17±0.14  | 99.22±0.10  |
| VGG16      | Average Pooling  | NC Ratio          | Low                  | 99.06±0.19  | 99.27±0.42  | 99.16±0.14  |
| VGG16      | Concatenation    | NC Ratio          | Low                  | 99.10±0.21  | 99.39±0.31  | 99.24±0.09  |
| VGG16      | Max Pooling      | NC Ratio          | Low                  | 99.36±0.10  | 98.92±0.27  | 99.14±0.10  |
| VGG16      | Weighted Average | NC Ratio          | Low                  | 99.16±0.19  | 99.31±0.20  | 99.24±0.03  |
| VGG16      | Attention        | Chromatin Density | Densely              | 98.52±0.39  | 95.87±0.95  | 97.17±0.30  |
| VGG16      | Average Pooling  | Chromatin Density | Densely              | 97.92±0.24  | 96.69±0.14  | 97.30±0.16  |
| VGG16      | Concatenation    | Chromatin Density | Densely              | 97.56±0.89  | 97.07±0.94  | 97.31±0.13  |
| VGG16      | Max Pooling      | Chromatin Density | Densely              | 97.97±0.36  | 96.74±0.78  | 97.35±0.22  |
| VGG16      | Weighted Average | Chromatin Density | Densely              | 98.09±0.52  | 96.40±0.61  | 97.23±0.08  |
| VGG16      | Attention        | Chromatin Density | Loosely              | 68.30±3.90  | 85.83±3.89  | 75.92±0.98  |
| VGG16      | Average Pooling  | Chromatin Density | Loosely              | 71.14±1.29  | 79.91±2.37  | 75.27±1.67  |
| VGG16      | Concatenation    | Chromatin Density | Loosely              | 73.12±3.84  | 76.07±9.06  | 74.15±2.59  |
| VGG16      | Max Pooling      | Chromatin Density | Loosely              | 71.86±3.83  | 80.37±3.73  | 75.73±0.72  |
| VGG16      | Weighted Average | Chromatin Density | Loosely              | 69.95±2.34  | 81.53±5.18  | 75.17±1.00  |
| VGG16      | Attention        | Cytoplasm Texture | Clear                | 97.81±0.51  | 97.13±0.38  | 97.46±0.07  |
| VGG16      | Average Pooling  | Cytoplasm Texture | Clear                | 98.36±0.54  | 96.56±0.54  | 97.45±0.03  |
| VGG16      | Concatenation    | Cytoplasm Texture | Clear                | 98.59±0.60  | 96.33±0.91  | 97.44±0.18  |
| VGG16      | Max Pooling      | Cytoplasm Texture | Clear                | 99.19±0.19  | 95.88±0.34  | 97.50±0.08  |
| VGG16      | Weighted Average | Cytoplasm Texture | Clear                | 98.57±0.70  | 96.37±1.14  | 97.45±0.25  |
| VGG16      | Attention        | Cytoplasm Texture | Frosted              | 89.27±1.09  | 91.61±2.04  | 90.41±0.48  |
| VGG16      | Average Pooling  | Cytoplasm Texture | Frosted              | 87.68±1.43  | 93.80±2.09  | 90.61±0.22  |
| VGG16      | Concatenation    | Cytoplasm Texture | Frosted              | 87.13±2.50  | 94.69±2.32  | 90.70±0.37  |
| VGG16      | Max Pooling      | Cytoplasm Texture | Frosted              | 85.98±0.90  | 96.98±0.74  | 91.14±0.19  |
| VGG16      | Weighted Average | Cytoplasm Texture | Frosted              | 87.30±3.11  | 94.58±2.72  | 90.72±0.50  |
| VGG16      | Attention        | Cytoplasm Color   | Blue                 | 85.78±2.36  | 85.41±3.33  | 85.53±0.87  |
| VGG16      | Average Pooling  | Cytoplasm Color   | Blue                 | 85.44±4.53  | 83.98±6.63  | 84.42±1.61  |
| VGG16      | Concatenation    | Cytoplasm Color   | Blue                 | 85.71±5.09  | 83.90±6.92  | 84.46±0.79  |
| VGG16      | Max Pooling      | Cytoplasm Color   | Blue                 | 81.45±2.55  | 91.23±2.67  | 86.01±0.52  |
| VGG16      | Weighted Average | Cytoplasm Color   | Blue                 | 84.98±2.16  | 84.81±3.50  | 84.82±0.77  |
| VGG16      | Attention        | Cytoplasm Color   | Light Blue           | 99.25±0.02  | 99.07±0.10  | 99.16±0.05  |
| VGG16      | Average Pooling  | Cytoplasm Color   | Light Blue           | 99.32±0.16  | 99.09±0.12  | 99.21±0.03  |
| VGG16      | Concatenation    | Cytoplasm Color   | Light Blue           | 99.48±0.28  | 99.02±0.20  | 99.25±0.04  |
| VGG16      | Max Pooling      | Cytoplasm Color   | Light Blue           | 99.54±0.26  | 98.89±0.14  | 99.21±0.06  |
| VGG16      | Weighted Average | Cytoplasm Color   | Light Blue           | 99.14±0.07  | 99.12±0.14  | 99.13±0.08  |
| VGG16      | Attention        | Cytoplasm Color   | Purple Blue          | 81.67±4.09  | 82.75±3.42  | 82.07±0.54  |
| VGG16      | Average Pooling  | Cytoplasm Color   | Purple Blue          | 79.57±4.44  | 81.57±7.01  | 80.26±1.57  |
| VGG16      | Concatenation    | Cytoplasm Color   | Purple Blue          | 79.70±7.76  | 82.35±10.39 | 80.21±1.67  |
| VGG16      | Max Pooling      | Cytoplasm Color   | Purple Blue          | 85.03±1.13  | 75.29±5.35  | 79.76±2.56  |
| VGG16      | Weighted Average | Cytoplasm Color   | Purple Blue          | 81.28±2.92  | 81.27±3.59  | 81.19±1.18  |
| VGG16      | Attention        | Cytoplasm Vacuole | No                   | 99.31±0.11  | 99.71±0.05  | 99.51±0.03  |
| VGG16      | Average Pooling  | Cytoplasm Vacuole | No                   | 99.27±0.10  | 99.71±0.05  | 99.49±0.04  |
| VGG16      | Concatenation    | Cytoplasm Vacuole | No                   | 99.45±0.02  | 99.67±0.02  | 99.56±0.02  |
| VGG16      | Max Pooling      | Cytoplasm Vacuole | No                   | 99.42±0.04  | 99.68±0.00  | 99.55±0.02  |
| VGG16      | Weighted Average | Cytoplasm Vacuole | No                   | 99.38±0.02  | 99.70±0.02  | 99.54±0.01  |
| VGG16      | Attention        | Cytoplasm Vacuole | Yes                  | 96.44±0.53  | 91.97±1.32  | 94.15±0.44  |
| VGG16      | Average Pooling  | Cytoplasm Vacuole | Yes                  | 96.42±0.55  | 91.43±1.13  | 93.85±0.48  |
| VGG16      | Concatenation    | Cytoplasm Vacuole | Yes                  | 96.09±0.22  | 93.61±0.22  | 94.83±0.19  |
| VGG16      | Max Pooling      | Cytoplasm Vacuole | Yes                  | 96.21±0.02  | 93.20±0.44  | 94.68±0.23  |
| VGG16      | Weighted Average | Cytoplasm Vacuole | Yes                  | 96.33±0.21  | 92.79±0.22  | 94.53±0.11  |
| VGG16      | Attention        | Granularity       | No                   | 99.34±0.07  | 99.59±0.07  | 99.47±0.03  |
| VGG16      | Average Pooling  | Granularity       | No                   | 99.38±0.00  | 99.55±0.17  | 99.46±0.09  |
| VGG16      | Concatenation    | Granularity       | No                   | 99.42±0.13  | 99.30±0.24  | 99.36±0.09  |
| VGG16      | Max Pooling      | Granularity       | No                   | 99.38±0.23  | 99.51±0.20  | 99.44±0.06  |
| VGG16      | Weighted Average | Granularity       | No                   | 99.34±0.06  | 99.55±0.13  | 99.44±0.06  |
| VGG16      | Attention        | Granularity       | Yes                  | 99.85±0.02  | 99.77±0.02  | 99.81±0.01  |
| VGG16      | Average Pooling  | Granularity       | Yes                  | 99.84±0.06  | 99.78±0.00  | 99.81±0.03  |
| VGG16      | Concatenation    | Granularity       | Yes                  | 99.75±0.08  | 99.80±0.05  | 99.77±0.03  |
| VGG16      | Max Pooling      | Granularity       | Yes                  | 99.83±0.07  | 99.78±0.08  | 99.80±0.02  |
| VGG16      | Weighted Average | Granularity       | Yes                  | 99.84±0.05  | 99.77±0.02  | 99.80±0.02  |
| VGG16      | Attention        | Granule Color     | Nil                  | 99.30±0.13  | 99.55±0.17  | 99.42±0.12  |
| VGG16      | Average Pooling  | Granule Color     | Nil                  | 99.34±0.07  | 99.67±0.13  | 99.51±0.10  |
| VGG16      | Concatenation    | Granule Color     | Nil                  | 99.26±0.11  | 99.42±0.17  | 99.34±0.03  |
| VGG16      | Max Pooling      | Granule Color     | Nil                  | 99.42±0.17  | 99.59±0.17  | 99.51±0.06  |
| VGG16      | Weighted Average | Granule Color     | Nil                  | 99.34±0.07  | 99.63±0.11  | 99.49±0.09  |
| VGG16      | Attention        | Granule Color     | Pink                 | 98.76±0.23  | 99.56±0.24  | 99.16±0.03  |
| VGG16      | Average Pooling  | Granule Color     | Pink                 | 98.70±0.33  | 99.63±0.19  | 99.16±0.15  |
| VGG16      | Concatenation    | Granule Color     | Pink                 | 98.89±0.18  | 99.02±0.43  | 98.96±0.15  |
| VGG16      | Max Pooling      | Granule Color     | Pink                 | 98.76±0.35  | 99.33±0.29  | 99.04±0.04  |
| VGG16      | Weighted Average | Granule Color     | Pink                 | 98.63±0.21  | 99.49±0.41  | 99.06±0.10  |
| VGG16      | Attention        | Granule Color     | Purple               | 98.91±0.90  | 96.08±1.24  | 97.47±0.22  |
| VGG16      | Average Pooling  | Granule Color     | Purple               | 99.18±0.50  | 96.17±0.57  | 97.65±0.15  |
| VGG16      | Concatenation    | Granule Color     | Purple               | 97.60±1.57  | 96.97±0.51  | 97.28±0.60  |
| VGG16      | Max Pooling      | Granule Color     | Purple               | 98.04±1.22  | 96.88±1.00  | 97.45±0.10  |
| VGG16      | Weighted Average | Granule Color     | Purple               | 98.92±1.08  | 96.08±0.79  | 97.47±0.12  |
| VGG16      | Attention        | Granule Color     | Red                  | 99.82±0.21  | 99.89±0.17  | 99.86±0.08  |
| VGG16      | Average Pooling  | Granule Color     | Red                  | 100.00±0.00 | 99.93±0.06  | 99.96±0.03  |
| VGG16      | Concatenation    | Granule Color     | Red                  | 99.86±0.15  | 99.82±0.06  | 99.84±0.09  |
| VGG16      | Max Pooling      | Granule Color     | Red                  | 100.00±0.00 | 99.71±0.25  | 99.86±0.13  |
| VGG16      | Weighted Average | Granule Color     | Red                  | 99.93±0.06  | 99.89±0.10  | 99.91±0.08  |
| VGG16      | Attention        | Granule Type      | Coarse               | 98.30±0.51  | 99.52±0.31  | 98.90±0.15  |
| VGG16      | Average Pooling  | Granule Type      | Coarse               | 98.48±0.54  | 99.62±0.15  | 99.05±0.30  |
| VGG16      | Concatenation    | Granule Type      | Coarse               | 97.48±1.16  | 99.71±0.00  | 98.58±0.59  |
| VGG16      | Max Pooling      | Granule Type      | Coarse               | 98.02±0.68  | 99.71±0.27  | 98.86±0.26  |
| VGG16      | Weighted Average | Granule Type      | Coarse               | 98.76±0.40  | 99.62±0.15  | 99.19±0.15  |
| VGG16      | Attention        | Granule Type      | Nil                  | 99.30±0.13  | 99.47±0.13  | 99.38±0.11  |
| VGG16      | Average Pooling  | Granule Type      | Nil                  | 99.34±0.07  | 99.55±0.17  | 99.44±0.11  |
| VGG16      | Concatenation    | Granule Type      | Nil                  | 99.30±0.17  | 99.38±0.20  | 99.34±0.03  |
| VGG16      | Max Pooling      | Granule Type      | Nil                  | 99.38±0.20  | 99.42±0.24  | 99.40±0.03  |
| VGG16      | Weighted Average | Granule Type      | Nil                  | 99.30±0.07  | 99.51±0.20  | 99.40±0.12  |
| VGG16      | Attention        | Granule Type      | Round                | 99.75±0.15  | 99.86±0.15  | 99.80±0.03  |
| VGG16      | Average Pooling  | Granule Type      | Round                | 99.86±0.06  | 99.93±0.06  | 99.89±0.00  |
| VGG16      | Concatenation    | Granule Type      | Round                | 99.75±0.15  | 99.82±0.06  | 99.78±0.09  |
| VGG16      | Max Pooling      | Granule Type      | Round                | 99.89±0.00  | 99.78±0.20  | 99.84±0.10  |
| VGG16      | Weighted Average | Granule Type      | Round                | 99.82±0.06  | 99.86±0.06  | 99.84±0.05  |
| VGG16      | Attention        | Granule Type      | Small                | 99.74±0.14  | 99.08±0.14  | 99.41±0.14  |
| VGG16      | Average Pooling  | Granule Type      | Small                | 99.80±0.09  | 99.18±0.14  | 99.49±0.11  |
| VGG16      | Concatenation    | Granule Type      | Small                | 99.77±0.14  | 98.85±0.21  | 99.31±0.05  |
| VGG16      | Max Pooling      | Granule Type      | Small                | 99.64±0.19  | 99.11±0.09  | 99.38±0.09  |
| VGG16      | Weighted Average | Granule Type      | Small                | 99.74±0.05  | 99.25±0.14  | 99.49±0.10  |
| ResNet50   | Attention        | Cell Size         | Big                  | 86.10±2.76  | 86.42±3.77  | 86.16±0.57  |
| ResNet50   | Average Pooling  | Cell Size         | Big                  | 83.59±3.38  | 90.32±4.34  | 86.69±0.12  |
| ResNet50   | Concatenation    | Cell Size         | Big                  | 87.71±2.99  | 82.34±5.87  | 84.75±1.80  |
| ResNet50   | Max Pooling      | Cell Size         | Big                  | 87.10±1.09  | 83.86±2.91  | 85.41±1.08  |
| ResNet50   | Weighted Average | Cell Size         | Big                  | 85.08±1.62  | 87.91±2.68  | 86.43±0.60  |
| ResNet50   | Attention        | Cell Size         | Small                | 83.52±3.00  | 82.72±4.57  | 82.98±0.80  |
| ResNet50   | Average Pooling  | Cell Size         | Small                | 87.30±4.52  | 77.97±6.61  | 82.07±1.87  |
| ResNet50   | Concatenation    | Cell Size         | Small                | 80.25±4.40  | 85.59±4.90  | 82.63±0.41  |
| ResNet50   | Max Pooling      | Cell Size         | Small                | 81.23±2.37  | 84.78±1.93  | 82.92±0.52  |
| ResNet50   | Weighted Average | Cell Size         | Small                | 84.71±2.40  | 81.08±2.96  | 82.79±0.61  |
| ResNet50   | Attention        | Cell Shape        | Irregular            | 87.52±2.39  | 85.62±3.04  | 86.49±0.42  |
| ResNet50   | Average Pooling  | Cell Shape        | Irregular            | 85.72±1.50  | 89.38±2.41  | 87.48±0.44  |
| ResNet50   | Concatenation    | Cell Shape        | Irregular            | 88.91±0.74  | 86.95±1.70  | 87.91±0.88  |
| ResNet50   | Max Pooling      | Cell Shape        | Irregular            | 88.67±1.42  | 87.38±0.77  | 88.01±0.34  |
| ResNet50   | Weighted Average | Cell Shape        | Irregular            | 88.44±2.11  | 86.95±3.58  | 87.62±1.15  |
| ResNet50   | Attention        | Cell Shape        | Round                | 95.84±0.80  | 96.40±0.89  | 96.11±0.03  |
| ResNet50   | Average Pooling  | Cell Shape        | Round                | 96.87±0.67  | 95.64±0.63  | 96.25±0.06  |
| ResNet50   | Concatenation    | Cell Shape        | Round                | 96.22±0.47  | 96.83±0.25  | 96.52±0.22  |
| ResNet50   | Max Pooling      | Cell Shape        | Round                | 96.33±0.20  | 96.73±0.48  | 96.53±0.15  |
| ResNet50   | Weighted Average | Cell Shape        | Round                | 96.22±0.98  | 96.65±0.83  | 96.43±0.25  |
| ResNet50   | Attention        | Nucleus Shape     | Irregular            | 66.03±3.58  | 65.03±6.12  | 65.24±1.26  |
| ResNet50   | Average Pooling  | Nucleus Shape     | Irregular            | 66.88±1.04  | 66.67±5.82  | 66.70±3.27  |
| ResNet50   | Concatenation    | Nucleus Shape     | Irregular            | 62.78±3.24  | 68.56±5.08  | 65.36±1.47  |
| ResNet50   | Max Pooling      | Nucleus Shape     | Irregular            | 67.43±1.73  | 64.65±4.32  | 65.93±2.21  |
| ResNet50   | Weighted Average | Nucleus Shape     | Irregular            | 66.63±1.43  | 65.40±6.73  | 65.81±2.82  |
| ResNet50   | Attention        | Nucleus Shape     | Segmented-Bilobed    | 82.17±3.21  | 81.48±2.74  | 81.74±0.51  |
| ResNet50   | Average Pooling  | Nucleus Shape     | Segmented-Bilobed    | 83.27±1.59  | 80.26±1.51  | 81.72±0.73  |
| ResNet50   | Concatenation    | Nucleus Shape     | Segmented-Bilobed    | 82.32±2.22  | 80.63±5.95  | 81.33±2.77  |
| ResNet50   | Max Pooling      | Nucleus Shape     | Segmented-Bilobed    | 82.42±3.82  | 80.30±6.68  | 81.08±1.82  |
| ResNet50   | Weighted Average | Nucleus Shape     | Segmented-Bilobed    | 84.16±2.79  | 77.32±0.52  | 80.58±1.50  |
| ResNet50   | Attention        | Nucleus Shape     | Segmented-Multilobed | 81.51±3.35  | 67.46±5.75  | 73.64±2.66  |
| ResNet50   | Average Pooling  | Nucleus Shape     | Segmented-Multilobed | 73.92±4.31  | 76.79±4.98  | 75.11±0.16  |
| ResNet50   | Concatenation    | Nucleus Shape     | Segmented-Multilobed | 83.10±4.09  | 65.63±6.31  | 73.07±2.92  |
| ResNet50   | Max Pooling      | Nucleus Shape     | Segmented-Multilobed | 76.99±7.43  | 74.16±5.64  | 75.11±0.34  |
| ResNet50   | Weighted Average | Nucleus Shape     | Segmented-Multilobed | 73.39±4.91  | 78.47±2.34  | 75.72±1.90  |
| ResNet50   | Attention        | Nucleus Shape     | Unsegmented-Band     | 81.64±2.36  | 91.50±1.05  | 86.27±0.98  |
| ResNet50   | Average Pooling  | Nucleus Shape     | Unsegmented-Band     | 85.19±4.41  | 88.17±4.34  | 86.48±0.75  |
| ResNet50   | Concatenation    | Nucleus Shape     | Unsegmented-Band     | 82.68±2.92  | 90.46±1.59  | 86.35±0.89  |
| ResNet50   | Max Pooling      | Nucleus Shape     | Unsegmented-Band     | 83.79±4.43  | 88.56±3.15  | 85.98±0.81  |
| ResNet50   | Weighted Average | Nucleus Shape     | Unsegmented-Band     | 83.95±3.85  | 89.03±3.31  | 86.30±0.57  |
| ResNet50   | Attention        | Nucleus Shape     | Unsegmented-Indented | 85.75±7.55  | 83.87±5.42  | 84.42±1.73  |
| ResNet50   | Average Pooling  | Nucleus Shape     | Unsegmented-Indented | 86.16±2.47  | 85.47±2.01  | 85.77±0.36  |
| ResNet50   | Concatenation    | Nucleus Shape     | Unsegmented-Indented | 82.95±4.90  | 86.54±3.91  | 84.54±1.55  |
| ResNet50   | Max Pooling      | Nucleus Shape     | Unsegmented-Indented | 85.73±5.18  | 85.24±5.33  | 85.23±0.50  |
| ResNet50   | Weighted Average | Nucleus Shape     | Unsegmented-Indented | 86.07±5.66  | 84.94±4.65  | 85.26±0.90  |
| ResNet50   | Attention        | Nucleus Shape     | Unsegmented-Round    | 89.03±4.49  | 85.68±9.59  | 86.87±3.36  |
| ResNet50   | Average Pooling  | Nucleus Shape     | Unsegmented-Round    | 91.80±0.23  | 88.09±0.76  | 89.90±0.29  |
| ResNet50   | Concatenation    | Nucleus Shape     | Unsegmented-Round    | 91.51±3.79  | 86.23±5.06  | 88.62±0.86  |
| ResNet50   | Max Pooling      | Nucleus Shape     | Unsegmented-Round    | 90.20±3.98  | 87.98±6.65  | 88.83±1.83  |
| ResNet50   | Weighted Average | Nucleus Shape     | Unsegmented-Round    | 89.52±2.53  | 89.51±2.40  | 89.46±0.03  |
| ResNet50   | Attention        | NC Ratio          | High                 | 96.25±0.63  | 93.51±0.62  | 94.86±0.55  |
| ResNet50   | Average Pooling  | NC Ratio          | High                 | 90.98±5.47  | 95.02±1.24  | 92.86±2.22  |
| ResNet50   | Concatenation    | NC Ratio          | High                 | 97.36±1.17  | 90.58±2.56  | 93.82±0.85  |
| ResNet50   | Max Pooling      | NC Ratio          | High                 | 96.56±1.25  | 92.27±0.65  | 94.37±0.94  |
| ResNet50   | Weighted Average | NC Ratio          | High                 | 96.70±1.95  | 91.82±2.05  | 94.16±0.33  |
| ResNet50   | Attention        | NC Ratio          | Low                  | 99.11±0.08  | 99.50±0.09  | 99.30±0.07  |
| ResNet50   | Average Pooling  | NC Ratio          | Low                  | 99.31±0.16  | 98.65±0.86  | 98.98±0.35  |
| ResNet50   | Concatenation    | NC Ratio          | Low                  | 98.72±0.34  | 99.66±0.16  | 99.18±0.09  |
| ResNet50   | Max Pooling      | NC Ratio          | Low                  | 98.94±0.09  | 99.55±0.17  | 99.24±0.13  |
| ResNet50   | Weighted Average | NC Ratio          | Low                  | 98.88±0.27  | 99.56±0.27  | 99.22±0.04  |
| ResNet50   | Attention        | Chromatin Density | Densely              | 97.97±0.57  | 96.59±0.77  | 97.27±0.11  |
| ResNet50   | Average Pooling  | Chromatin Density | Densely              | 98.22±0.61  | 96.31±1.02  | 97.25±0.23  |
| ResNet50   | Concatenation    | Chromatin Density | Densely              | 98.01±0.33  | 96.62±0.38  | 97.31±0.07  |
| ResNet50   | Max Pooling      | Chromatin Density | Densely              | 98.16±0.69  | 96.34±0.99  | 97.24±0.17  |
| ResNet50   | Weighted Average | Chromatin Density | Densely              | 97.84±0.31  | 96.68±0.40  | 97.26±0.05  |
| ResNet50   | Attention        | Chromatin Density | Loosely              | 70.89±3.06  | 80.37±5.73  | 75.14±0.75  |
| ResNet50   | Average Pooling  | Chromatin Density | Loosely              | 70.11±4.60  | 82.81±6.13  | 75.65±0.40  |
| ResNet50   | Concatenation    | Chromatin Density | Loosely              | 70.99±1.52  | 80.72±3.35  | 75.49±0.87  |
| ResNet50   | Max Pooling      | Chromatin Density | Loosely              | 70.06±4.12  | 82.23±6.93  | 75.36±0.68  |
| ResNet50   | Weighted Average | Chromatin Density | Loosely              | 70.95±1.72  | 79.09±3.17  | 74.74±0.51  |
| ResNet50   | Attention        | Cytoplasm Texture | Clear                | 98.55±0.47  | 96.48±0.27  | 97.50±0.16  |
| ResNet50   | Average Pooling  | Cytoplasm Texture | Clear                | 97.99±1.15  | 96.91±0.69  | 97.44±0.23  |
| ResNet50   | Concatenation    | Cytoplasm Texture | Clear                | 98.79±0.34  | 96.00±0.38  | 97.37±0.04  |
| ResNet50   | Max Pooling      | Cytoplasm Texture | Clear                | 98.42±1.04  | 96.53±1.18  | 97.45±0.11  |
| ResNet50   | Weighted Average | Cytoplasm Texture | Clear                | 98.41±0.49  | 96.46±0.62  | 97.43±0.11  |
| ResNet50   | Attention        | Cytoplasm Texture | Frosted              | 87.48±0.69  | 94.53±1.80  | 90.86±0.69  |
| ResNet50   | Average Pooling  | Cytoplasm Texture | Frosted              | 88.70±1.83  | 92.29±4.58  | 90.37±1.33  |
| ResNet50   | Concatenation    | Cytoplasm Texture | Frosted              | 86.16±0.97  | 95.47±1.28  | 90.56±0.06  |
| ResNet50   | Max Pooling      | Cytoplasm Texture | Frosted              | 87.77±3.19  | 93.96±4.05  | 90.65±0.28  |
| ResNet50   | Weighted Average | Cytoplasm Texture | Frosted              | 87.42±1.76  | 94.01±1.92  | 90.57±0.28  |
| ResNet50   | Attention        | Cytoplasm Color   | Blue                 | 84.80±4.18  | 87.38±5.21  | 85.87±0.52  |
| ResNet50   | Average Pooling  | Cytoplasm Color   | Blue                 | 85.55±0.83  | 84.96±0.64  | 85.25±0.44  |
| ResNet50   | Concatenation    | Cytoplasm Color   | Blue                 | 87.46±2.47  | 79.52±7.09  | 83.10±3.50  |
| ResNet50   | Max Pooling      | Cytoplasm Color   | Blue                 | 83.15±2.55  | 87.60±3.15  | 85.25±0.64  |
| ResNet50   | Weighted Average | Cytoplasm Color   | Blue                 | 84.67±1.80  | 89.42±1.19  | 86.96±0.62  |
| ResNet50   | Attention        | Cytoplasm Color   | Light Blue           | 99.44±0.07  | 99.24±0.05  | 99.34±0.01  |
| ResNet50   | Average Pooling  | Cytoplasm Color   | Light Blue           | 98.79±0.68  | 99.24±0.29  | 99.01±0.24  |
| ResNet50   | Concatenation    | Cytoplasm Color   | Light Blue           | 99.07±0.22  | 99.35±0.08  | 99.21±0.09  |
| ResNet50   | Max Pooling      | Cytoplasm Color   | Light Blue           | 99.28±0.20  | 99.17±0.06  | 99.22±0.07  |
| ResNet50   | Weighted Average | Cytoplasm Color   | Light Blue           | 99.37±0.23  | 99.12±0.20  | 99.24±0.02  |
| ResNet50   | Attention        | Cytoplasm Color   | Purple Blue          | 83.63±5.69  | 80.39±6.90  | 81.61±1.40  |
| ResNet50   | Average Pooling  | Cytoplasm Color   | Purple Blue          | 81.62±1.81  | 79.71±3.34  | 80.59±1.30  |
| ResNet50   | Concatenation    | Cytoplasm Color   | Purple Blue          | 77.46±5.41  | 84.41±4.18  | 80.60±2.39  |
| ResNet50   | Max Pooling      | Cytoplasm Color   | Purple Blue          | 83.42±3.14  | 77.94±3.78  | 80.49±1.39  |
| ResNet50   | Weighted Average | Cytoplasm Color   | Purple Blue          | 85.47±1.26  | 80.59±1.63  | 82.94±0.90  |
| ResNet50   | Attention        | Cytoplasm Vacuole | No                   | 99.30±0.03  | 99.68±0.00  | 99.49±0.02  |
| ResNet50   | Average Pooling  | Cytoplasm Vacuole | No                   | 99.31±0.26  | 99.66±0.05  | 99.49±0.11  |
| ResNet50   | Concatenation    | Cytoplasm Vacuole | No                   | 99.44±0.03  | 99.67±0.04  | 99.56±0.03  |
| ResNet50   | Max Pooling      | Cytoplasm Vacuole | No                   | 99.34±0.10  | 99.67±0.04  | 99.50±0.03  |
| ResNet50   | Weighted Average | Cytoplasm Vacuole | No                   | 99.34±0.11  | 99.66±0.02  | 99.50±0.05  |
| ResNet50   | Attention        | Cytoplasm Vacuole | Yes                  | 96.15±0.02  | 91.84±0.38  | 93.95±0.20  |
| ResNet50   | Average Pooling  | Cytoplasm Vacuole | Yes                  | 95.90±0.46  | 91.97±3.05  | 93.87±1.41  |
| ResNet50   | Concatenation    | Cytoplasm Vacuole | Yes                  | 96.08±0.44  | 93.47±0.38  | 94.76±0.40  |
| ResNet50   | Max Pooling      | Cytoplasm Vacuole | Yes                  | 96.04±0.40  | 92.24±1.13  | 94.10±0.44  |
| ResNet50   | Weighted Average | Cytoplasm Vacuole | Yes                  | 95.90±0.20  | 92.24±1.31  | 94.03±0.66  |
| ResNet50   | Attention        | Granularity       | No                   | 99.38±0.11  | 99.38±0.11  | 99.38±0.06  |
| ResNet50   | Average Pooling  | Granularity       | No                   | 99.46±0.24  | 99.30±0.29  | 99.38±0.06  |
| ResNet50   | Concatenation    | Granularity       | No                   | 99.26±0.30  | 99.38±0.11  | 99.32±0.11  |
| ResNet50   | Max Pooling      | Granularity       | No                   | 99.22±0.35  | 99.30±0.17  | 99.26±0.15  |
| ResNet50   | Weighted Average | Granularity       | No                   | 99.22±0.17  | 99.51±0.11  | 99.36±0.14  |
| ResNet50   | Attention        | Granularity       | Yes                  | 99.78±0.04  | 99.78±0.04  | 99.78±0.02  |
| ResNet50   | Average Pooling  | Granularity       | Yes                  | 99.75±0.10  | 99.81±0.08  | 99.78±0.02  |
| ResNet50   | Concatenation    | Granularity       | Yes                  | 99.78±0.04  | 99.74±0.11  | 99.76±0.04  |
| ResNet50   | Max Pooling      | Granularity       | Yes                  | 99.75±0.06  | 99.72±0.12  | 99.74±0.05  |
| ResNet50   | Weighted Average | Granularity       | Yes                  | 99.83±0.04  | 99.72±0.06  | 99.77±0.05  |
| ResNet50   | Attention        | Granule Color     | Nil                  | 99.38±0.11  | 99.55±0.07  | 99.46±0.07  |
| ResNet50   | Average Pooling  | Granule Color     | Nil                  | 99.47±0.24  | 99.46±0.17  | 99.46±0.07  |
| ResNet50   | Concatenation    | Granule Color     | Nil                  | 99.22±0.33  | 99.38±0.11  | 99.30±0.12  |
| ResNet50   | Max Pooling      | Granule Color     | Nil                  | 99.38±0.23  | 99.42±0.07  | 99.40±0.12  |
| ResNet50   | Weighted Average | Granule Color     | Nil                  | 99.18±0.07  | 99.63±0.23  | 99.40±0.12  |
| ResNet50   | Attention        | Granule Color     | Pink                 | 98.66±0.14  | 99.60±0.16  | 99.13±0.12  |
| ResNet50   | Average Pooling  | Granule Color     | Pink                 | 98.89±0.09  | 99.29±0.09  | 99.09±0.08  |
| ResNet50   | Concatenation    | Granule Color     | Pink                 | 98.82±0.19  | 99.12±0.19  | 98.97±0.13  |
| ResNet50   | Max Pooling      | Granule Color     | Pink                 | 98.57±0.28  | 99.49±0.16  | 99.03±0.07  |
| ResNet50   | Weighted Average | Granule Color     | Pink                 | 98.99±0.16  | 98.99±0.19  | 98.99±0.12  |
| ResNet50   | Attention        | Granule Color     | Purple               | 99.45±0.25  | 96.52±0.49  | 97.96±0.22  |
| ResNet50   | Average Pooling  | Granule Color     | Purple               | 98.20±0.37  | 97.15±0.38  | 97.67±0.19  |
| ResNet50   | Concatenation    | Granule Color     | Purple               | 98.11±0.48  | 96.79±0.86  | 97.44±0.26  |
| ResNet50   | Max Pooling      | Granule Color     | Purple               | 99.09±0.62  | 96.61±0.75  | 97.83±0.13  |
| ResNet50   | Weighted Average | Granule Color     | Purple               | 98.11±0.24  | 97.15±0.38  | 97.63±0.15  |
| ResNet50   | Attention        | Granule Color     | Red                  | 99.93±0.06  | 99.96±0.06  | 99.95±0.00  |
| ResNet50   | Average Pooling  | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ResNet50   | Concatenation    | Granule Color     | Red                  | 99.93±0.06  | 100.00±0.00 | 99.96±0.03  |
| ResNet50   | Max Pooling      | Granule Color     | Red                  | 99.96±0.06  | 99.93±0.06  | 99.95±0.05  |
| ResNet50   | Weighted Average | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ResNet50   | Attention        | Granule Type      | Coarse               | 98.67±0.39  | 99.62±0.41  | 99.14±0.00  |
| ResNet50   | Average Pooling  | Granule Type      | Coarse               | 98.39±0.15  | 99.90±0.15  | 99.14±0.13  |
| ResNet50   | Concatenation    | Granule Type      | Coarse               | 98.39±0.39  | 99.71±0.27  | 99.05±0.20  |
| ResNet50   | Max Pooling      | Granule Type      | Coarse               | 98.49±0.15  | 99.90±0.15  | 99.19±0.08  |
| ResNet50   | Weighted Average | Granule Type      | Coarse               | 98.58±0.45  | 99.71±0.27  | 99.14±0.26  |
| ResNet50   | Attention        | Granule Type      | Nil                  | 99.34±0.17  | 99.34±0.07  | 99.34±0.12  |
| ResNet50   | Average Pooling  | Granule Type      | Nil                  | 99.51±0.20  | 99.30±0.17  | 99.40±0.07  |
| ResNet50   | Concatenation    | Granule Type      | Nil                  | 99.30±0.29  | 99.22±0.07  | 99.26±0.11  |
| ResNet50   | Max Pooling      | Granule Type      | Nil                  | 99.30±0.29  | 99.30±0.17  | 99.30±0.13  |
| ResNet50   | Weighted Average | Granule Type      | Nil                  | 99.18±0.13  | 99.42±0.17  | 99.30±0.14  |
| ResNet50   | Attention        | Granule Type      | Round                | 99.78±0.10  | 99.96±0.06  | 99.87±0.03  |
| ResNet50   | Average Pooling  | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ResNet50   | Concatenation    | Granule Type      | Round                | 99.82±0.06  | 100.00±0.00 | 99.91±0.03  |
| ResNet50   | Max Pooling      | Granule Type      | Round                | 99.89±0.00  | 99.96±0.06  | 99.93±0.03  |
| ResNet50   | Weighted Average | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ResNet50   | Attention        | Granule Type      | Small                | 99.57±0.05  | 99.08±0.05  | 99.33±0.03  |
| ResNet50   | Average Pooling  | Granule Type      | Small                | 99.64±0.14  | 99.18±0.11  | 99.41±0.05  |
| ResNet50   | Concatenation    | Granule Type      | Small                | 99.60±0.00  | 99.05±0.19  | 99.33±0.10  |
| ResNet50   | Max Pooling      | Granule Type      | Small                | 99.60±0.09  | 99.05±0.14  | 99.33±0.05  |
| ResNet50   | Weighted Average | Granule Type      | Small                | 99.70±0.18  | 99.02±0.09  | 99.36±0.08  |
| ViT-B/16   | Attention        | Cell Size         | Big                  | 84.83±2.81  | 85.04±3.94  | 84.83±0.49  |
| ViT-B/16   | Average Pooling  | Cell Size         | Big                  | 86.37±2.89  | 86.97±5.39  | 86.52±1.38  |
| ViT-B/16   | Concatenation    | Cell Size         | Big                  | 86.19±2.61  | 84.51±4.59  | 85.22±1.09  |
| ViT-B/16   | Max Pooling      | Cell Size         | Big                  | 85.42±4.53  | 86.64±6.28  | 85.76±0.92  |
| ViT-B/16   | Weighted Average | Cell Size         | Big                  | 86.16±1.81  | 86.91±4.02  | 86.46±1.23  |
| ViT-B/16   | Attention        | Cell Size         | Small                | 81.87±3.24  | 81.17±5.13  | 81.35±1.12  |
| ViT-B/16   | Average Pooling  | Cell Size         | Small                | 84.32±4.56  | 82.94±5.01  | 83.41±0.54  |
| ViT-B/16   | Concatenation    | Cell Size         | Small                | 81.76±3.66  | 83.23±4.48  | 82.33±0.32  |
| ViT-B/16   | Max Pooling      | Cell Size         | Small                | 83.92±5.17  | 81.29±7.76  | 82.19±1.50  |
| ViT-B/16   | Weighted Average | Cell Size         | Small                | 84.04±3.51  | 82.82±3.30  | 83.32±0.59  |
| ViT-B/16   | Attention        | Cell Shape        | Irregular            | 88.62±0.51  | 83.81±0.27  | 86.15±0.32  |
| ViT-B/16   | Average Pooling  | Cell Shape        | Irregular            | 89.37±2.08  | 85.05±2.33  | 87.12±0.75  |
| ViT-B/16   | Concatenation    | Cell Shape        | Irregular            | 90.28±0.35  | 84.10±0.90  | 87.08±0.63  |
| ViT-B/16   | Max Pooling      | Cell Shape        | Irregular            | 87.70±4.39  | 85.57±3.04  | 86.50±0.67  |
| ViT-B/16   | Weighted Average | Cell Shape        | Irregular            | 88.83±0.91  | 85.90±1.48  | 87.34±0.81  |
| ViT-B/16   | Attention        | Cell Shape        | Round                | 95.35±0.08  | 96.86±0.16  | 96.10±0.10  |
| ViT-B/16   | Average Pooling  | Cell Shape        | Round                | 95.70±0.62  | 97.03±0.73  | 96.36±0.21  |
| ViT-B/16   | Concatenation    | Cell Shape        | Round                | 95.45±0.25  | 97.36±0.08  | 96.40±0.16  |
| ViT-B/16   | Max Pooling      | Cell Shape        | Round                | 95.83±0.78  | 96.40±1.57  | 96.10±0.40  |
| ViT-B/16   | Weighted Average | Cell Shape        | Round                | 95.93±0.41  | 96.85±0.31  | 96.38±0.21  |
| ViT-B/16   | Attention        | Nucleus Shape     | Irregular            | 66.03±3.74  | 61.99±2.81  | 63.82±0.39  |
| ViT-B/16   | Average Pooling  | Nucleus Shape     | Irregular            | 62.68±2.44  | 72.10±3.87  | 66.97±1.16  |
| ViT-B/16   | Concatenation    | Nucleus Shape     | Irregular            | 63.92±2.52  | 65.66±7.01  | 64.52±2.17  |
| ViT-B/16   | Max Pooling      | Nucleus Shape     | Irregular            | 64.49±1.37  | 68.06±4.83  | 66.12±1.74  |
| ViT-B/16   | Weighted Average | Nucleus Shape     | Irregular            | 62.30±2.15  | 69.19±6.13  | 65.39±2.13  |
| ViT-B/16   | Attention        | Nucleus Shape     | Segmented-Bilobed    | 76.63±1.61  | 80.96±2.24  | 78.70±0.27  |
| ViT-B/16   | Average Pooling  | Nucleus Shape     | Segmented-Bilobed    | 82.33±2.16  | 72.80±2.32  | 77.22±0.51  |
| ViT-B/16   | Concatenation    | Nucleus Shape     | Segmented-Bilobed    | 76.13±2.30  | 79.02±4.80  | 77.42±1.30  |
| ViT-B/16   | Max Pooling      | Nucleus Shape     | Segmented-Bilobed    | 77.75±0.94  | 79.09±2.05  | 78.39±0.54  |
| ViT-B/16   | Weighted Average | Nucleus Shape     | Segmented-Bilobed    | 79.49±3.44  | 76.77±2.95  | 78.01±0.12  |
| ViT-B/16   | Attention        | Nucleus Shape     | Segmented-Multilobed | 73.56±1.17  | 64.43±1.77  | 68.67±0.56  |
| ViT-B/16   | Average Pooling  | Nucleus Shape     | Segmented-Multilobed | 74.97±3.19  | 66.75±3.98  | 70.48±1.01  |
| ViT-B/16   | Concatenation    | Nucleus Shape     | Segmented-Multilobed | 75.22±8.50  | 62.36±9.07  | 67.32±1.62  |
| ViT-B/16   | Max Pooling      | Nucleus Shape     | Segmented-Multilobed | 72.43±5.07  | 67.22±6.02  | 69.39±1.19  |
| ViT-B/16   | Weighted Average | Nucleus Shape     | Segmented-Multilobed | 78.72±3.51  | 60.53±6.11  | 68.15±2.77  |
| ViT-B/16   | Attention        | Nucleus Shape     | Unsegmented-Band     | 83.79±2.51  | 85.78±1.45  | 84.75±1.19  |
| ViT-B/16   | Average Pooling  | Nucleus Shape     | Unsegmented-Band     | 77.88±0.47  | 92.02±0.60  | 84.36±0.53  |
| ViT-B/16   | Concatenation    | Nucleus Shape     | Unsegmented-Band     | 83.14±2.51  | 86.17±1.99  | 84.58±0.71  |
| ViT-B/16   | Max Pooling      | Nucleus Shape     | Unsegmented-Band     | 85.23±2.48  | 84.40±1.85  | 84.77±0.67  |
| ViT-B/16   | Weighted Average | Nucleus Shape     | Unsegmented-Band     | 79.12±1.69  | 92.07±0.87  | 85.09±0.69  |
| ViT-B/16   | Attention        | Nucleus Shape     | Unsegmented-Indented | 85.29±3.74  | 82.49±3.94  | 83.73±0.38  |
| ViT-B/16   | Average Pooling  | Nucleus Shape     | Unsegmented-Indented | 86.05±2.82  | 80.12±2.77  | 82.91±0.17  |
| ViT-B/16   | Concatenation    | Nucleus Shape     | Unsegmented-Indented | 87.07±3.31  | 79.89±3.09  | 83.23±0.41  |
| ViT-B/16   | Max Pooling      | Nucleus Shape     | Unsegmented-Indented | 81.66±1.31  | 85.93±1.71  | 83.72±0.46  |
| ViT-B/16   | Weighted Average | Nucleus Shape     | Unsegmented-Indented | 87.61±4.62  | 79.36±4.13  | 83.10±0.12  |
| ViT-B/16   | Attention        | Nucleus Shape     | Unsegmented-Round    | 85.49±3.86  | 87.65±4.07  | 86.42±0.34  |
| ViT-B/16   | Average Pooling  | Nucleus Shape     | Unsegmented-Round    | 87.92±0.86  | 87.32±2.02  | 87.60±0.69  |
| ViT-B/16   | Concatenation    | Nucleus Shape     | Unsegmented-Round    | 83.87±2.16  | 90.60±0.35  | 87.09±1.00  |
| ViT-B/16   | Max Pooling      | Nucleus Shape     | Unsegmented-Round    | 89.37±2.99  | 83.17±2.72  | 86.09±0.37  |
| ViT-B/16   | Weighted Average | Nucleus Shape     | Unsegmented-Round    | 86.88±1.59  | 88.74±1.26  | 87.79±0.69  |
| ViT-B/16   | Attention        | NC Ratio          | High                 | 95.77±1.41  | 91.82±1.87  | 93.73±0.50  |
| ViT-B/16   | Average Pooling  | NC Ratio          | High                 | 96.91±0.65  | 91.73±0.74  | 94.25±0.15  |
| ViT-B/16   | Concatenation    | NC Ratio          | High                 | 93.63±2.69  | 95.38±1.22  | 94.47±0.75  |
| ViT-B/16   | Max Pooling      | NC Ratio          | High                 | 95.24±1.85  | 92.98±2.56  | 94.06±0.46  |
| ViT-B/16   | Weighted Average | NC Ratio          | High                 | 96.84±1.23  | 91.82±1.75  | 94.25±0.60  |
| ViT-B/16   | Attention        | NC Ratio          | Low                  | 98.88±0.25  | 99.44±0.20  | 99.16±0.06  |
| ViT-B/16   | Average Pooling  | NC Ratio          | Low                  | 98.87±0.10  | 99.60±0.09  | 99.23±0.02  |
| ViT-B/16   | Concatenation    | NC Ratio          | Low                  | 99.36±0.16  | 99.09±0.40  | 99.23±0.12  |
| ViT-B/16   | Max Pooling      | NC Ratio          | Low                  | 99.04±0.34  | 99.35±0.27  | 99.19±0.04  |
| ViT-B/16   | Weighted Average | NC Ratio          | Low                  | 98.88±0.24  | 99.58±0.17  | 99.23±0.07  |
| ViT-B/16   | Attention        | Chromatin Density | Densely              | 97.35±0.15  | 97.11±0.41  | 97.23±0.14  |
| ViT-B/16   | Average Pooling  | Chromatin Density | Densely              | 98.19±0.32  | 96.54±1.10  | 97.36±0.42  |
| ViT-B/16   | Concatenation    | Chromatin Density | Densely              | 97.65±0.64  | 97.21±0.61  | 97.43±0.17  |
| ViT-B/16   | Max Pooling      | Chromatin Density | Densely              | 97.76±0.39  | 97.12±0.11  | 97.44±0.15  |
| ViT-B/16   | Weighted Average | Chromatin Density | Densely              | 98.06±0.17  | 96.94±0.57  | 97.50±0.24  |
| ViT-B/16   | Attention        | Chromatin Density | Loosely              | 72.44±2.53  | 74.10±1.65  | 73.22±0.66  |
| ViT-B/16   | Average Pooling  | Chromatin Density | Loosely              | 71.39±5.45  | 82.58±3.27  | 76.38±2.08  |
| ViT-B/16   | Concatenation    | Chromatin Density | Loosely              | 74.05±3.00  | 77.00±6.46  | 75.31±2.31  |
| ViT-B/16   | Max Pooling      | Chromatin Density | Loosely              | 73.46±0.54  | 78.16±3.87  | 75.71±2.01  |
| ViT-B/16   | Weighted Average | Chromatin Density | Loosely              | 73.20±3.24  | 81.18±1.79  | 76.93±1.43  |
| ViT-B/16   | Attention        | Cytoplasm Texture | Clear                | 98.55±0.84  | 96.62±0.88  | 97.57±0.08  |
| ViT-B/16   | Average Pooling  | Cytoplasm Texture | Clear                | 98.15±1.19  | 96.56±1.32  | 97.33±0.09  |
| ViT-B/16   | Concatenation    | Cytoplasm Texture | Clear                | 98.27±0.96  | 96.84±0.94  | 97.54±0.03  |
| ViT-B/16   | Max Pooling      | Cytoplasm Texture | Clear                | 97.40±1.11  | 97.56±0.76  | 97.48±0.21  |
| ViT-B/16   | Weighted Average | Cytoplasm Texture | Clear                | 97.96±1.37  | 96.56±1.60  | 97.23±0.14  |
| ViT-B/16   | Attention        | Cytoplasm Texture | Frosted              | 88.05±2.47  | 94.48±3.26  | 91.08±0.36  |
| ViT-B/16   | Average Pooling  | Cytoplasm Texture | Frosted              | 87.79±3.56  | 92.92±4.65  | 90.14±0.26  |
| ViT-B/16   | Concatenation    | Cytoplasm Texture | Frosted              | 88.64±2.62  | 93.39±3.75  | 90.87±0.41  |
| ViT-B/16   | Max Pooling      | Cytoplasm Texture | Frosted              | 90.68±2.18  | 89.95±4.43  | 90.22±1.17  |
| ViT-B/16   | Weighted Average | Cytoplasm Texture | Frosted              | 87.83±4.53  | 92.14±5.41  | 89.72±0.23  |
| ViT-B/16   | Attention        | Cytoplasm Color   | Blue                 | 83.38±3.61  | 88.74±3.61  | 85.86±0.46  |
| ViT-B/16   | Average Pooling  | Cytoplasm Color   | Blue                 | 82.11±3.49  | 88.28±2.94  | 84.99±0.60  |
| ViT-B/16   | Concatenation    | Cytoplasm Color   | Blue                 | 87.86±2.60  | 82.24±5.57  | 84.80±1.84  |
| ViT-B/16   | Max Pooling      | Cytoplasm Color   | Blue                 | 83.70±3.23  | 88.96±2.77  | 86.18±1.02  |
| ViT-B/16   | Weighted Average | Cytoplasm Color   | Blue                 | 84.22±3.12  | 87.68±2.85  | 85.84±0.89  |
| ViT-B/16   | Attention        | Cytoplasm Color   | Light Blue           | 99.41±0.23  | 99.12±0.05  | 99.27±0.09  |
| ViT-B/16   | Average Pooling  | Cytoplasm Color   | Light Blue           | 99.38±0.22  | 99.07±0.08  | 99.22±0.07  |
| ViT-B/16   | Concatenation    | Cytoplasm Color   | Light Blue           | 98.69±0.78  | 99.32±0.27  | 99.00±0.26  |
| ViT-B/16   | Max Pooling      | Cytoplasm Color   | Light Blue           | 99.31±0.18  | 99.19±0.12  | 99.25±0.04  |
| ViT-B/16   | Weighted Average | Cytoplasm Color   | Light Blue           | 99.32±0.29  | 99.18±0.14  | 99.25±0.07  |
| ViT-B/16   | Attention        | Cytoplasm Color   | Purple Blue          | 84.42±3.29  | 78.43±6.30  | 81.09±1.95  |
| ViT-B/16   | Average Pooling  | Cytoplasm Color   | Purple Blue          | 83.33±2.18  | 76.57±5.44  | 79.66±2.06  |
| ViT-B/16   | Concatenation    | Cytoplasm Color   | Purple Blue          | 81.18±2.38  | 84.02±2.31  | 82.52±0.15  |
| ViT-B/16   | Max Pooling      | Cytoplasm Color   | Purple Blue          | 85.33±1.97  | 78.73±5.14  | 81.79±2.51  |
| ViT-B/16   | Weighted Average | Cytoplasm Color   | Purple Blue          | 83.81±2.69  | 79.80±4.33  | 81.65±1.75  |
| ViT-B/16   | Attention        | Cytoplasm Vacuole | No                   | 99.38±0.16  | 99.61±0.17  | 99.50±0.01  |
| ViT-B/16   | Average Pooling  | Cytoplasm Vacuole | No                   | 99.37±0.14  | 99.54±0.23  | 99.46±0.08  |
| ViT-B/16   | Concatenation    | Cytoplasm Vacuole | No                   | 99.48±0.00  | 99.66±0.02  | 99.57±0.01  |
| ViT-B/16   | Max Pooling      | Cytoplasm Vacuole | No                   | 99.44±0.03  | 99.67±0.04  | 99.56±0.01  |
| ViT-B/16   | Weighted Average | Cytoplasm Vacuole | No                   | 99.45±0.02  | 99.58±0.11  | 99.52±0.07  |
| ViT-B/16   | Attention        | Cytoplasm Vacuole | Yes                  | 95.44±1.79  | 92.79±1.86  | 94.07±0.12  |
| ViT-B/16   | Average Pooling  | Cytoplasm Vacuole | Yes                  | 94.66±2.44  | 92.65±1.64  | 93.61±0.88  |
| ViT-B/16   | Concatenation    | Cytoplasm Vacuole | Yes                  | 95.97±0.21  | 93.88±0.00  | 94.91±0.10  |
| ViT-B/16   | Max Pooling      | Cytoplasm Vacuole | Yes                  | 96.09±0.42  | 93.47±0.38  | 94.76±0.11  |
| ViT-B/16   | Weighted Average | Cytoplasm Vacuole | Yes                  | 95.04±1.28  | 93.61±0.22  | 94.31±0.74  |
| ViT-B/16   | Attention        | Granularity       | No                   | 99.30±0.07  | 99.55±0.17  | 99.42±0.09  |
| ViT-B/16   | Average Pooling  | Granularity       | No                   | 99.30±0.23  | 99.34±0.33  | 99.32±0.06  |
| ViT-B/16   | Concatenation    | Granularity       | No                   | 99.30±0.07  | 99.26±0.11  | 99.28±0.09  |
| ViT-B/16   | Max Pooling      | Granularity       | No                   | 99.22±0.13  | 99.55±0.13  | 99.38±0.11  |
| ViT-B/16   | Weighted Average | Granularity       | No                   | 99.42±0.17  | 99.26±0.34  | 99.34±0.17  |
| ViT-B/16   | Attention        | Granularity       | Yes                  | 99.84±0.06  | 99.75±0.02  | 99.80±0.03  |
| ViT-B/16   | Average Pooling  | Granularity       | Yes                  | 99.77±0.12  | 99.75±0.08  | 99.76±0.02  |
| ViT-B/16   | Concatenation    | Granularity       | Yes                  | 99.74±0.04  | 99.75±0.02  | 99.75±0.03  |
| ViT-B/16   | Max Pooling      | Granularity       | Yes                  | 99.84±0.05  | 99.72±0.05  | 99.78±0.04  |
| ViT-B/16   | Weighted Average | Granularity       | Yes                  | 99.74±0.12  | 99.80±0.06  | 99.77±0.06  |
| ViT-B/16   | Attention        | Granule Color     | Nil                  | 99.38±0.11  | 99.55±0.13  | 99.46±0.12  |
| ViT-B/16   | Average Pooling  | Granule Color     | Nil                  | 99.22±0.36  | 99.42±0.29  | 99.32±0.06  |
| ViT-B/16   | Concatenation    | Granule Color     | Nil                  | 99.30±0.07  | 99.34±0.17  | 99.32±0.11  |
| ViT-B/16   | Max Pooling      | Granule Color     | Nil                  | 99.22±0.24  | 99.55±0.13  | 99.38±0.15  |
| ViT-B/16   | Weighted Average | Granule Color     | Nil                  | 99.34±0.24  | 99.30±0.26  | 99.32±0.10  |
| ViT-B/16   | Attention        | Granule Color     | Pink                 | 98.86±0.29  | 99.16±0.19  | 99.01±0.05  |
| ViT-B/16   | Average Pooling  | Granule Color     | Pink                 | 98.53±0.26  | 99.53±0.29  | 99.03±0.10  |
| ViT-B/16   | Concatenation    | Granule Color     | Pink                 | 98.37±0.19  | 99.70±0.09  | 99.03±0.10  |
| ViT-B/16   | Max Pooling      | Granule Color     | Pink                 | 98.66±0.14  | 99.46±0.11  | 99.06±0.12  |
| ViT-B/16   | Weighted Average | Granule Color     | Pink                 | 98.43±0.19  | 99.60±0.25  | 99.01±0.16  |
| ViT-B/16   | Attention        | Granule Color     | Purple               | 98.02±0.49  | 96.88±0.94  | 97.44±0.23  |
| ViT-B/16   | Average Pooling  | Granule Color     | Purple               | 99.08±0.14  | 95.90±0.51  | 97.46±0.20  |
| ViT-B/16   | Concatenation    | Granule Color     | Purple               | 99.54±0.15  | 95.99±0.65  | 97.73±0.30  |
| ViT-B/16   | Max Pooling      | Granule Color     | Purple               | 99.17±0.25  | 95.90±0.62  | 97.51±0.20  |
| ViT-B/16   | Weighted Average | Granule Color     | Purple               | 98.99±0.15  | 95.99±0.25  | 97.47±0.19  |
| ViT-B/16   | Attention        | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ViT-B/16   | Average Pooling  | Granule Color     | Red                  | 99.96±0.06  | 100.00±0.00 | 99.98±0.03  |
| ViT-B/16   | Concatenation    | Granule Color     | Red                  | 100.00±0.00 | 99.96±0.06  | 99.98±0.03  |
| ViT-B/16   | Max Pooling      | Granule Color     | Red                  | 99.82±0.15  | 100.00±0.00 | 99.91±0.08  |
| ViT-B/16   | Weighted Average | Granule Color     | Red                  | 99.96±0.06  | 99.96±0.06  | 99.96±0.03  |
| ViT-B/16   | Attention        | Granule Type      | Coarse               | 98.95±0.54  | 99.71±0.00  | 99.33±0.27  |
| ViT-B/16   | Average Pooling  | Granule Type      | Coarse               | 98.48±0.39  | 99.62±0.15  | 99.05±0.15  |
| ViT-B/16   | Concatenation    | Granule Type      | Coarse               | 98.86±0.00  | 99.62±0.15  | 99.23±0.08  |
| ViT-B/16   | Max Pooling      | Granule Type      | Coarse               | 98.85±0.00  | 99.52±0.15  | 99.19±0.08  |
| ViT-B/16   | Weighted Average | Granule Type      | Coarse               | 98.39±0.30  | 99.71±0.00  | 99.05±0.15  |
| ViT-B/16   | Attention        | Granule Type      | Nil                  | 99.34±0.07  | 99.42±0.13  | 99.38±0.10  |
| ViT-B/16   | Average Pooling  | Granule Type      | Nil                  | 99.22±0.28  | 99.30±0.29  | 99.26±0.00  |
| ViT-B/16   | Concatenation    | Granule Type      | Nil                  | 99.30±0.07  | 99.22±0.17  | 99.26±0.11  |
| ViT-B/16   | Max Pooling      | Granule Type      | Nil                  | 99.22±0.24  | 99.42±0.13  | 99.32±0.15  |
| ViT-B/16   | Weighted Average | Granule Type      | Nil                  | 99.26±0.20  | 99.22±0.24  | 99.24±0.09  |
| ViT-B/16   | Attention        | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ViT-B/16   | Average Pooling  | Granule Type      | Round                | 99.86±0.06  | 100.00±0.00 | 99.93±0.03  |
| ViT-B/16   | Concatenation    | Granule Type      | Round                | 99.89±0.00  | 99.82±0.06  | 99.86±0.03  |
| ViT-B/16   | Max Pooling      | Granule Type      | Round                | 99.75±0.11  | 100.00±0.00 | 99.87±0.06  |
| ViT-B/16   | Weighted Average | Granule Type      | Round                | 99.86±0.06  | 99.93±0.12  | 99.89±0.05  |
| ViT-B/16   | Attention        | Granule Type      | Small                | 99.67±0.05  | 99.25±0.19  | 99.46±0.12  |
| ViT-B/16   | Average Pooling  | Granule Type      | Small                | 99.64±0.23  | 99.05±0.29  | 99.34±0.07  |
| ViT-B/16   | Concatenation    | Granule Type      | Small                | 99.34±0.10  | 99.21±0.00  | 99.28±0.05  |
| ViT-B/16   | Max Pooling      | Granule Type      | Small                | 99.74±0.05  | 99.11±0.18  | 99.42±0.07  |
| ViT-B/16   | Weighted Average | Granule Type      | Small                | 99.60±0.18  | 99.11±0.24  | 99.36±0.16  |
| ConvNeXt-T | Attention        | Cell Size         | Big                  | 87.13±1.25  | 85.95±1.50  | 86.52±0.24  |
| ConvNeXt-T | Average Pooling  | Cell Size         | Big                  | 86.31±2.23  | 86.76±2.40  | 86.49±0.32  |
| ConvNeXt-T | Concatenation    | Cell Size         | Big                  | 87.48±0.99  | 82.84±3.13  | 85.06±1.20  |
| ConvNeXt-T | Max Pooling      | Cell Size         | Big                  | 89.16±1.42  | 81.87±4.36  | 85.28±1.78  |
| ConvNeXt-T | Weighted Average | Cell Size         | Big                  | 89.50±2.63  | 81.91±5.78  | 85.37±2.02  |
| ConvNeXt-T | Attention        | Cell Size         | Small                | 83.15±1.17  | 84.44±1.95  | 83.77±0.41  |
| ConvNeXt-T | Average Pooling  | Cell Size         | Small                | 83.80±1.92  | 83.06±3.72  | 83.35±1.04  |
| ConvNeXt-T | Concatenation    | Cell Size         | Small                | 80.42±2.64  | 85.47±1.87  | 82.82±0.57  |
| ConvNeXt-T | Max Pooling      | Cell Size         | Small                | 80.02±3.33  | 87.74±2.36  | 83.63±0.83  |
| ConvNeXt-T | Weighted Average | Cell Size         | Small                | 80.26±4.31  | 88.00±4.02  | 83.80±0.58  |
| ConvNeXt-T | Attention        | Cell Shape        | Irregular            | 87.63±2.56  | 89.14±2.57  | 88.32±0.21  |
| ConvNeXt-T | Average Pooling  | Cell Shape        | Irregular            | 91.35±1.58  | 86.00±1.86  | 88.57±0.25  |
| ConvNeXt-T | Concatenation    | Cell Shape        | Irregular            | 88.03±0.76  | 89.86±2.00  | 88.92±0.85  |
| ConvNeXt-T | Max Pooling      | Cell Shape        | Irregular            | 90.62±0.15  | 87.86±0.13  | 89.22±0.14  |
| ConvNeXt-T | Weighted Average | Cell Shape        | Irregular            | 90.99±1.36  | 86.52±2.54  | 88.67±0.70  |
| ConvNeXt-T | Attention        | Cell Shape        | Round                | 96.82±0.70  | 96.29±1.00  | 96.55±0.17  |
| ConvNeXt-T | Average Pooling  | Cell Shape        | Round                | 95.99±0.49  | 97.61±0.52  | 96.79±0.01  |
| ConvNeXt-T | Concatenation    | Cell Shape        | Round                | 97.03±0.56  | 96.43±0.31  | 96.73±0.21  |
| ConvNeXt-T | Max Pooling      | Cell Shape        | Round                | 96.49±0.04  | 97.35±0.04  | 96.92±0.04  |
| ConvNeXt-T | Weighted Average | Cell Shape        | Round                | 96.13±0.68  | 97.49±0.48  | 96.80±0.11  |
| ConvNeXt-T | Attention        | Nucleus Shape     | Irregular            | 68.68±1.01  | 68.94±3.55  | 68.78±1.99  |
| ConvNeXt-T | Average Pooling  | Nucleus Shape     | Irregular            | 66.14±3.27  | 65.66±2.91  | 65.79±0.44  |
| ConvNeXt-T | Concatenation    | Nucleus Shape     | Irregular            | 63.71±3.53  | 69.44±7.18  | 66.14±1.89  |
| ConvNeXt-T | Max Pooling      | Nucleus Shape     | Irregular            | 68.97±1.45  | 68.81±2.94  | 68.84±0.79  |
| ConvNeXt-T | Weighted Average | Nucleus Shape     | Irregular            | 69.40±2.23  | 67.17±3.51  | 68.18±1.25  |
| ConvNeXt-T | Attention        | Nucleus Shape     | Segmented-Bilobed    | 82.26±1.07  | 84.56±1.74  | 83.38±0.55  |
| ConvNeXt-T | Average Pooling  | Nucleus Shape     | Segmented-Bilobed    | 83.59±0.98  | 81.59±0.89  | 82.57±0.60  |
| ConvNeXt-T | Concatenation    | Nucleus Shape     | Segmented-Bilobed    | 81.77±0.70  | 82.47±1.94  | 82.10±0.64  |
| ConvNeXt-T | Max Pooling      | Nucleus Shape     | Segmented-Bilobed    | 84.89±1.24  | 80.93±0.87  | 82.86±0.97  |
| ConvNeXt-T | Weighted Average | Nucleus Shape     | Segmented-Bilobed    | 84.17±1.73  | 80.63±0.87  | 82.35±0.57  |
| ConvNeXt-T | Attention        | Nucleus Shape     | Segmented-Multilobed | 81.83±2.46  | 74.40±2.77  | 77.87±0.42  |
| ConvNeXt-T | Average Pooling  | Nucleus Shape     | Segmented-Multilobed | 77.45±0.80  | 75.52±2.88  | 76.44±1.40  |
| ConvNeXt-T | Concatenation    | Nucleus Shape     | Segmented-Multilobed | 78.03±3.73  | 73.76±2.46  | 75.74±0.72  |
| ConvNeXt-T | Max Pooling      | Nucleus Shape     | Segmented-Multilobed | 76.26±4.13  | 76.95±4.03  | 76.44±0.61  |
| ConvNeXt-T | Weighted Average | Nucleus Shape     | Segmented-Multilobed | 77.33±1.85  | 77.43±2.44  | 77.33±0.32  |
| ConvNeXt-T | Attention        | Nucleus Shape     | Unsegmented-Band     | 87.51±3.43  | 88.47±3.27  | 87.89±0.26  |
| ConvNeXt-T | Average Pooling  | Nucleus Shape     | Unsegmented-Band     | 85.74±1.36  | 89.34±2.17  | 87.47±0.34  |
| ConvNeXt-T | Concatenation    | Nucleus Shape     | Unsegmented-Band     | 86.22±1.90  | 87.52±1.27  | 86.84±0.49  |
| ConvNeXt-T | Max Pooling      | Nucleus Shape     | Unsegmented-Band     | 85.61±2.25  | 89.77±3.07  | 87.58±0.48  |
| ConvNeXt-T | Weighted Average | Nucleus Shape     | Unsegmented-Band     | 84.95±2.63  | 89.68±4.36  | 87.15±0.88  |
| ConvNeXt-T | Attention        | Nucleus Shape     | Unsegmented-Indented | 87.10±3.18  | 87.84±0.92  | 87.43±1.18  |
| ConvNeXt-T | Average Pooling  | Nucleus Shape     | Unsegmented-Indented | 85.88±3.61  | 85.93±2.80  | 85.82±0.69  |
| ConvNeXt-T | Concatenation    | Nucleus Shape     | Unsegmented-Indented | 87.71±1.23  | 84.86±2.20  | 86.24±0.83  |
| ConvNeXt-T | Max Pooling      | Nucleus Shape     | Unsegmented-Indented | 88.30±0.34  | 85.93±0.49  | 87.10±0.40  |
| ConvNeXt-T | Weighted Average | Nucleus Shape     | Unsegmented-Indented | 87.63±3.59  | 84.86±3.41  | 86.11±0.47  |
| ConvNeXt-T | Attention        | Nucleus Shape     | Unsegmented-Round    | 90.49±0.66  | 89.29±2.47  | 89.87±1.06  |
| ConvNeXt-T | Average Pooling  | Nucleus Shape     | Unsegmented-Round    | 89.35±3.24  | 88.85±4.16  | 88.98±0.73  |
| ConvNeXt-T | Concatenation    | Nucleus Shape     | Unsegmented-Round    | 90.88±1.97  | 87.87±0.61  | 89.34±1.06  |
| ConvNeXt-T | Max Pooling      | Nucleus Shape     | Unsegmented-Round    | 88.65±1.98  | 91.58±2.06  | 90.06±0.23  |
| ConvNeXt-T | Weighted Average | Nucleus Shape     | Unsegmented-Round    | 87.50±4.12  | 90.93±4.12  | 89.03±0.07  |
| ConvNeXt-T | Attention        | NC Ratio          | High                 | 97.38±0.81  | 92.44±0.14  | 94.85±0.34  |
| ConvNeXt-T | Average Pooling  | NC Ratio          | High                 | 96.29±0.62  | 92.27±0.25  | 94.24±0.24  |
| ConvNeXt-T | Concatenation    | NC Ratio          | High                 | 97.05±1.26  | 92.89±1.11  | 94.91±0.18  |
| ConvNeXt-T | Max Pooling      | NC Ratio          | High                 | 96.10±1.58  | 93.24±1.51  | 94.63±0.03  |
| ConvNeXt-T | Weighted Average | NC Ratio          | High                 | 95.63±0.67  | 93.24±1.24  | 94.42±0.31  |
| ConvNeXt-T | Attention        | NC Ratio          | Low                  | 98.97±0.02  | 99.66±0.11  | 99.31±0.05  |
| ConvNeXt-T | Average Pooling  | NC Ratio          | Low                  | 98.94±0.03  | 99.51±0.09  | 99.23±0.04  |
| ConvNeXt-T | Concatenation    | NC Ratio          | Low                  | 99.03±0.15  | 99.61±0.17  | 99.32±0.03  |
| ConvNeXt-T | Max Pooling      | NC Ratio          | Low                  | 99.07±0.20  | 99.47±0.23  | 99.27±0.01  |
| ConvNeXt-T | Weighted Average | NC Ratio          | Low                  | 99.07±0.17  | 99.41±0.10  | 99.24±0.03  |
| ConvNeXt-T | Attention        | Chromatin Density | Densely              | 97.92±0.42  | 96.67±0.31  | 97.29±0.11  |
| ConvNeXt-T | Average Pooling  | Chromatin Density | Densely              | 97.93±0.40  | 97.04±0.81  | 97.48±0.21  |
| ConvNeXt-T | Concatenation    | Chromatin Density | Densely              | 97.33±0.66  | 97.16±0.52  | 97.24±0.09  |
| ConvNeXt-T | Max Pooling      | Chromatin Density | Densely              | 97.80±0.23  | 97.04±0.68  | 97.42±0.24  |
| ConvNeXt-T | Weighted Average | Chromatin Density | Densely              | 97.71±0.46  | 97.46±0.52  | 97.58±0.08  |
| ConvNeXt-T | Attention        | Chromatin Density | Loosely              | 71.04±1.16  | 79.91±4.25  | 75.15±1.69  |
| ConvNeXt-T | Average Pooling  | Chromatin Density | Loosely              | 73.75±4.72  | 79.91±4.15  | 76.51±0.61  |
| ConvNeXt-T | Concatenation    | Chromatin Density | Loosely              | 72.77±1.96  | 73.87±6.76  | 73.12±2.45  |
| ConvNeXt-T | Max Pooling      | Chromatin Density | Loosely              | 73.30±4.13  | 78.63±2.44  | 75.76±1.15  |
| ConvNeXt-T | Weighted Average | Chromatin Density | Loosely              | 75.95±2.93  | 77.58±4.75  | 76.61±1.19  |
| ConvNeXt-T | Attention        | Cytoplasm Texture | Clear                | 98.85±0.29  | 96.57±0.81  | 97.69±0.28  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Texture | Clear                | 98.47±0.39  | 96.98±0.48  | 97.72±0.22  |
| ConvNeXt-T | Concatenation    | Cytoplasm Texture | Clear                | 98.61±0.37  | 96.73±0.21  | 97.66±0.10  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Texture | Clear                | 98.23±0.39  | 97.13±0.18  | 97.68±0.12  |
| ConvNeXt-T | Weighted Average | Cytoplasm Texture | Clear                | 98.33±0.44  | 97.10±0.59  | 97.71±0.14  |
| ConvNeXt-T | Attention        | Cytoplasm Texture | Frosted              | 87.97±2.38  | 95.68±1.12  | 91.63±0.80  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Texture | Frosted              | 89.05±1.46  | 94.22±1.51  | 91.55±0.77  |
| ConvNeXt-T | Concatenation    | Cytoplasm Texture | Frosted              | 88.31±0.54  | 94.74±1.45  | 91.40±0.47  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Texture | Frosted              | 89.42±0.44  | 93.28±1.52  | 91.30±0.54  |
| ConvNeXt-T | Weighted Average | Cytoplasm Texture | Frosted              | 89.41±1.75  | 93.65±1.71  | 91.46±0.43  |
| ConvNeXt-T | Attention        | Cytoplasm Color   | Blue                 | 85.89±2.68  | 88.21±3.25  | 86.95±0.25  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Color   | Blue                 | 80.61±3.22  | 91.23±3.70  | 85.48±0.58  |
| ConvNeXt-T | Concatenation    | Cytoplasm Color   | Blue                 | 85.98±1.36  | 85.56±1.26  | 85.76±0.57  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Color   | Blue                 | 86.80±2.38  | 85.71±3.09  | 86.19±0.99  |
| ConvNeXt-T | Weighted Average | Cytoplasm Color   | Blue                 | 84.87±3.87  | 88.28±3.01  | 86.44±0.70  |
| ConvNeXt-T | Attention        | Cytoplasm Color   | Light Blue           | 99.44±0.08  | 99.09±0.07  | 99.27±0.02  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Color   | Light Blue           | 99.37±0.16  | 99.14±0.11  | 99.25±0.06  |
| ConvNeXt-T | Concatenation    | Cytoplasm Color   | Light Blue           | 99.18±0.22  | 99.34±0.12  | 99.26±0.07  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Color   | Light Blue           | 99.21±0.19  | 99.25±0.06  | 99.23±0.09  |
| ConvNeXt-T | Weighted Average | Cytoplasm Color   | Light Blue           | 99.41±0.19  | 99.17±0.06  | 99.29±0.07  |
| ConvNeXt-T | Attention        | Cytoplasm Color   | Purple Blue          | 84.22±3.13  | 82.84±4.30  | 83.39±0.60  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Color   | Purple Blue          | 87.97±3.52  | 73.73±6.08  | 80.00±2.25  |
| ConvNeXt-T | Concatenation    | Cytoplasm Color   | Purple Blue          | 82.15±1.90  | 81.67±2.72  | 81.86±0.72  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Color   | Purple Blue          | 83.16±2.26  | 84.02±4.42  | 83.49±1.44  |
| ConvNeXt-T | Weighted Average | Cytoplasm Color   | Purple Blue          | 84.59±2.30  | 81.08±6.78  | 82.60±2.31  |
| ConvNeXt-T | Attention        | Cytoplasm Vacuole | No                   | 99.36±0.04  | 99.66±0.02  | 99.51±0.03  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Vacuole | No                   | 99.46±0.02  | 99.66±0.02  | 99.56±0.00  |
| ConvNeXt-T | Concatenation    | Cytoplasm Vacuole | No                   | 99.45±0.02  | 99.66±0.02  | 99.56±0.01  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Vacuole | No                   | 99.46±0.02  | 99.65±0.03  | 99.56±0.01  |
| ConvNeXt-T | Weighted Average | Cytoplasm Vacuole | No                   | 99.44±0.06  | 99.66±0.02  | 99.55±0.02  |
| ConvNeXt-T | Attention        | Cytoplasm Vacuole | Yes                  | 95.91±0.23  | 92.52±0.44  | 94.18±0.34  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Vacuole | Yes                  | 95.96±0.21  | 93.74±0.22  | 94.84±0.01  |
| ConvNeXt-T | Concatenation    | Cytoplasm Vacuole | Yes                  | 95.96±0.21  | 93.61±0.22  | 94.77±0.11  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Vacuole | Yes                  | 95.83±0.36  | 93.74±0.22  | 94.77±0.10  |
| ConvNeXt-T | Weighted Average | Cytoplasm Vacuole | Yes                  | 95.95±0.19  | 93.47±0.65  | 94.69±0.24  |
| ConvNeXt-T | Attention        | Granularity       | No                   | 99.22±0.06  | 99.51±0.20  | 99.36±0.09  |
| ConvNeXt-T | Average Pooling  | Granularity       | No                   | 99.55±0.07  | 99.51±0.20  | 99.53±0.09  |
| ConvNeXt-T | Concatenation    | Granularity       | No                   | 99.55±0.07  | 99.38±0.30  | 99.46±0.17  |
| ConvNeXt-T | Max Pooling      | Granularity       | No                   | 99.34±0.17  | 99.59±0.17  | 99.47±0.03  |
| ConvNeXt-T | Weighted Average | Granularity       | No                   | 99.34±0.17  | 99.59±0.17  | 99.47±0.09  |
| ConvNeXt-T | Attention        | Granularity       | Yes                  | 99.83±0.07  | 99.72±0.02  | 99.77±0.03  |
| ConvNeXt-T | Average Pooling  | Granularity       | Yes                  | 99.83±0.07  | 99.84±0.02  | 99.83±0.03  |
| ConvNeXt-T | Concatenation    | Granularity       | Yes                  | 99.78±0.11  | 99.84±0.02  | 99.81±0.06  |
| ConvNeXt-T | Max Pooling      | Granularity       | Yes                  | 99.85±0.06  | 99.77±0.06  | 99.81±0.01  |
| ConvNeXt-T | Weighted Average | Granularity       | Yes                  | 99.85±0.06  | 99.77±0.06  | 99.81±0.03  |
| ConvNeXt-T | Attention        | Granule Color     | Nil                  | 99.26±0.11  | 99.51±0.11  | 99.38±0.06  |
| ConvNeXt-T | Average Pooling  | Granule Color     | Nil                  | 99.26±0.11  | 99.63±0.11  | 99.44±0.06  |
| ConvNeXt-T | Concatenation    | Granule Color     | Nil                  | 99.51±0.00  | 99.55±0.13  | 99.53±0.07  |
| ConvNeXt-T | Max Pooling      | Granule Color     | Nil                  | 99.42±0.13  | 99.55±0.13  | 99.49±0.07  |
| ConvNeXt-T | Weighted Average | Granule Color     | Nil                  | 99.18±0.07  | 99.63±0.00  | 99.40±0.03  |
| ConvNeXt-T | Attention        | Granule Color     | Pink                 | 98.60±0.24  | 99.49±0.09  | 99.04±0.08  |
| ConvNeXt-T | Average Pooling  | Granule Color     | Pink                 | 98.47±0.05  | 99.46±0.05  | 98.96±0.05  |
| ConvNeXt-T | Concatenation    | Granule Color     | Pink                 | 98.76±0.05  | 99.53±0.14  | 99.14±0.09  |
| ConvNeXt-T | Max Pooling      | Granule Color     | Pink                 | 98.79±0.18  | 99.43±0.14  | 99.11±0.07  |
| ConvNeXt-T | Weighted Average | Granule Color     | Pink                 | 98.66±0.14  | 99.46±0.05  | 99.06±0.07  |
| ConvNeXt-T | Attention        | Granule Color     | Purple               | 98.99±0.38  | 96.08±0.75  | 97.51±0.27  |
| ConvNeXt-T | Average Pooling  | Granule Color     | Purple               | 98.99±0.29  | 95.63±0.14  | 97.28±0.12  |
| ConvNeXt-T | Concatenation    | Granule Color     | Purple               | 98.82±0.38  | 96.70±0.14  | 97.75±0.14  |
| ConvNeXt-T | Max Pooling      | Granule Color     | Purple               | 98.64±0.25  | 96.70±0.51  | 97.66±0.32  |
| ConvNeXt-T | Weighted Average | Granule Color     | Purple               | 98.99±0.15  | 95.90±0.62  | 97.42±0.38  |
| ConvNeXt-T | Attention        | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ConvNeXt-T | Average Pooling  | Granule Color     | Red                  | 100.00±0.00 | 99.96±0.06  | 99.98±0.03  |
| ConvNeXt-T | Concatenation    | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ConvNeXt-T | Max Pooling      | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ConvNeXt-T | Weighted Average | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ConvNeXt-T | Attention        | Granule Type      | Coarse               | 98.58±0.26  | 99.71±0.00  | 99.14±0.13  |
| ConvNeXt-T | Average Pooling  | Granule Type      | Coarse               | 98.86±0.26  | 99.62±0.15  | 99.23±0.08  |
| ConvNeXt-T | Concatenation    | Granule Type      | Coarse               | 98.49±0.30  | 99.90±0.15  | 99.19±0.07  |
| ConvNeXt-T | Max Pooling      | Granule Type      | Coarse               | 98.48±0.40  | 99.71±0.00  | 99.09±0.20  |
| ConvNeXt-T | Weighted Average | Granule Type      | Coarse               | 98.57±0.45  | 99.42±0.27  | 99.00±0.13  |
| ConvNeXt-T | Attention        | Granule Type      | Nil                  | 99.34±0.24  | 99.38±0.11  | 99.36±0.09  |
| ConvNeXt-T | Average Pooling  | Granule Type      | Nil                  | 99.30±0.17  | 99.55±0.17  | 99.42±0.13  |
| ConvNeXt-T | Concatenation    | Granule Type      | Nil                  | 99.46±0.06  | 99.34±0.26  | 99.40±0.12  |
| ConvNeXt-T | Max Pooling      | Granule Type      | Nil                  | 99.34±0.06  | 99.42±0.13  | 99.38±0.06  |
| ConvNeXt-T | Weighted Average | Granule Type      | Nil                  | 99.18±0.07  | 99.51±0.00  | 99.34±0.03  |
| ConvNeXt-T | Attention        | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ConvNeXt-T | Average Pooling  | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ConvNeXt-T | Concatenation    | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ConvNeXt-T | Max Pooling      | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ConvNeXt-T | Weighted Average | Granule Type      | Round                | 99.86±0.06  | 100.00±0.00 | 99.93±0.03  |
| ConvNeXt-T | Attention        | Granule Type      | Small                | 99.70±0.09  | 99.18±0.19  | 99.44±0.05  |
| ConvNeXt-T | Average Pooling  | Granule Type      | Small                | 99.77±0.05  | 99.21±0.18  | 99.49±0.12  |
| ConvNeXt-T | Concatenation    | Granule Type      | Small                | 99.67±0.14  | 99.18±0.05  | 99.42±0.05  |
| ConvNeXt-T | Max Pooling      | Granule Type      | Small                | 99.74±0.11  | 99.15±0.14  | 99.44±0.11  |
| ConvNeXt-T | Weighted Average | Granule Type      | Small                | 99.77±0.05  | 99.08±0.21  | 99.42±0.10  |