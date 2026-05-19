Results of cell structure-aware recognition model using predicted segmentation maps, reported in Section 6 of the main paper. 

| Backbone   | Aggregation      | Attribute Name    | Attribute Value      | Precision   | Recall      | F-measure   |
|:-----------|:-----------------|:------------------|:---------------------|:------------|:------------|:------------|
| VGG16      | Attention        | Cell Size         | Big                  | 85.49±3.83  | 85.99±7.81  | 85.43±2.22  |
| VGG16      | Average Pooling  | Cell Size         | Big                  | 86.11±2.01  | 86.09±4.54  | 86.00±1.32  |
| VGG16      | Concatenation    | Cell Size         | Big                  | 83.31±1.17  | 88.97±1.83  | 86.03±0.53  |
| VGG16      | Max Pooling      | Cell Size         | Big                  | 86.48±2.31  | 83.96±3.79  | 85.12±1.02  |
| VGG16      | Weighted Average | Cell Size         | Big                  | 87.11±0.87  | 84.15±2.38  | 85.58±0.83  |
| VGG16      | Attention        | Cell Size         | Small                | 83.48±6.30  | 81.60±6.69  | 82.13±0.17  |
| VGG16      | Average Pooling  | Cell Size         | Small                | 83.27±3.92  | 82.87±3.67  | 82.93±0.19  |
| VGG16      | Concatenation    | Cell Size         | Small                | 85.36±1.77  | 78.18±2.23  | 81.58±0.75  |
| VGG16      | Max Pooling      | Cell Size         | Small                | 81.22±2.84  | 83.80±3.76  | 82.39±0.65  |
| VGG16      | Weighted Average | Cell Size         | Small                | 81.48±1.96  | 84.76±1.58  | 83.05±0.29  |
| VGG16      | Attention        | Cell Shape        | Irregular            | 83.73±1.53  | 88.24±1.48  | 85.91±0.58  |
| VGG16      | Average Pooling  | Cell Shape        | Irregular            | 86.48±1.77  | 86.10±1.47  | 86.26±0.17  |
| VGG16      | Concatenation    | Cell Shape        | Irregular            | 89.08±3.18  | 82.38±2.95  | 85.51±0.39  |
| VGG16      | Max Pooling      | Cell Shape        | Irregular            | 81.96±5.60  | 87.33±3.42  | 84.37±1.55  |
| VGG16      | Weighted Average | Cell Shape        | Irregular            | 87.32±1.20  | 85.71±1.00  | 86.50±0.38  |
| VGG16      | Attention        | Cell Shape        | Round                | 96.52±0.41  | 94.98±0.61  | 95.74±0.21  |
| VGG16      | Average Pooling  | Cell Shape        | Round                | 95.95±0.38  | 96.05±0.65  | 96.00±0.14  |
| VGG16      | Concatenation    | Cell Shape        | Round                | 94.98±0.75  | 97.00±1.11  | 95.97±0.19  |
| VGG16      | Max Pooling      | Cell Shape        | Round                | 96.25±0.91  | 94.21±2.50  | 95.19±0.86  |
| VGG16      | Weighted Average | Cell Shape        | Round                | 95.85±0.26  | 96.36±0.42  | 96.11±0.14  |
| VGG16      | Attention        | Nucleus Shape     | Irregular            | 63.72±3.69  | 68.31±8.20  | 65.54±1.62  |
| VGG16      | Average Pooling  | Nucleus Shape     | Irregular            | 62.67±1.76  | 65.66±17.72 | 63.04±9.20  |
| VGG16      | Concatenation    | Nucleus Shape     | Irregular            | 66.80±0.94  | 58.21±6.88  | 62.00±3.75  |
| VGG16      | Max Pooling      | Nucleus Shape     | Irregular            | 66.96±4.40  | 61.99±8.95  | 63.85±2.63  |
| VGG16      | Weighted Average | Nucleus Shape     | Irregular            | 61.71±5.36  | 66.79±18.80 | 62.36±7.22  |
| VGG16      | Attention        | Nucleus Shape     | Segmented-Bilobed    | 80.65±3.23  | 77.62±2.92  | 79.01±0.59  |
| VGG16      | Average Pooling  | Nucleus Shape     | Segmented-Bilobed    | 77.96±2.76  | 80.37±3.53  | 79.06±0.62  |
| VGG16      | Concatenation    | Nucleus Shape     | Segmented-Bilobed    | 77.91±3.21  | 78.98±4.76  | 78.30±1.61  |
| VGG16      | Max Pooling      | Nucleus Shape     | Segmented-Bilobed    | 76.22±1.08  | 81.70±2.82  | 78.83±1.01  |
| VGG16      | Weighted Average | Nucleus Shape     | Segmented-Bilobed    | 80.90±2.40  | 77.10±2.55  | 78.90±0.25  |
| VGG16      | Attention        | Nucleus Shape     | Segmented-Multilobed | 74.39±2.69  | 70.49±1.26  | 72.35±0.94  |
| VGG16      | Average Pooling  | Nucleus Shape     | Segmented-Multilobed | 81.55±4.94  | 63.48±7.01  | 70.99±2.47  |
| VGG16      | Concatenation    | Nucleus Shape     | Segmented-Multilobed | 72.11±8.12  | 70.18±10.03 | 70.23±0.93  |
| VGG16      | Max Pooling      | Nucleus Shape     | Segmented-Multilobed | 79.17±8.66  | 63.40±10.06 | 69.44±3.53  |
| VGG16      | Weighted Average | Nucleus Shape     | Segmented-Multilobed | 74.64±3.56  | 68.26±4.97  | 71.11±1.10  |
| VGG16      | Attention        | Nucleus Shape     | Unsegmented-Band     | 84.14±2.46  | 88.86±2.86  | 86.37±0.11  |
| VGG16      | Average Pooling  | Nucleus Shape     | Unsegmented-Band     | 84.84±0.97  | 88.95±0.96  | 86.84±0.63  |
| VGG16      | Concatenation    | Nucleus Shape     | Unsegmented-Band     | 86.51±2.45  | 85.83±3.29  | 86.09±0.65  |
| VGG16      | Max Pooling      | Nucleus Shape     | Unsegmented-Band     | 84.68±3.53  | 87.82±2.65  | 86.14±0.59  |
| VGG16      | Weighted Average | Nucleus Shape     | Unsegmented-Band     | 83.04±1.85  | 90.07±1.74  | 86.39±0.39  |
| VGG16      | Attention        | Nucleus Shape     | Unsegmented-Indented | 83.52±5.25  | 84.56±3.19  | 83.87±1.25  |
| VGG16      | Average Pooling  | Nucleus Shape     | Unsegmented-Indented | 83.47±5.28  | 83.94±2.80  | 83.55±1.37  |
| VGG16      | Concatenation    | Nucleus Shape     | Unsegmented-Indented | 82.56±3.17  | 83.87±3.71  | 83.10±0.23  |
| VGG16      | Max Pooling      | Nucleus Shape     | Unsegmented-Indented | 85.26±2.10  | 82.42±3.97  | 83.73±1.26  |
| VGG16      | Weighted Average | Nucleus Shape     | Unsegmented-Indented | 86.00±3.71  | 82.34±5.51  | 83.93±1.13  |
| VGG16      | Attention        | Nucleus Shape     | Unsegmented-Round    | 89.55±3.19  | 83.39±7.51  | 86.10±2.47  |
| VGG16      | Average Pooling  | Nucleus Shape     | Unsegmented-Round    | 87.51±0.35  | 88.85±1.39  | 88.17±0.69  |
| VGG16      | Concatenation    | Nucleus Shape     | Unsegmented-Round    | 85.59±3.52  | 90.27±2.45  | 87.80±0.95  |
| VGG16      | Max Pooling      | Nucleus Shape     | Unsegmented-Round    | 85.75±0.65  | 88.74±0.87  | 87.22±0.24  |
| VGG16      | Weighted Average | Nucleus Shape     | Unsegmented-Round    | 88.28±1.92  | 87.65±1.40  | 87.94±0.26  |
| VGG16      | Attention        | NC Ratio          | High                 | 93.18±1.13  | 94.49±0.75  | 93.82±0.39  |
| VGG16      | Average Pooling  | NC Ratio          | High                 | 93.45±1.83  | 94.58±1.00  | 94.00±0.98  |
| VGG16      | Concatenation    | NC Ratio          | High                 | 94.91±3.44  | 92.53±2.84  | 93.62±0.29  |
| VGG16      | Max Pooling      | NC Ratio          | High                 | 94.65±0.78  | 94.13±0.43  | 94.39±0.18  |
| VGG16      | Weighted Average | NC Ratio          | High                 | 93.46±1.74  | 94.49±1.56  | 93.95±0.19  |
| VGG16      | Attention        | NC Ratio          | Low                  | 99.24±0.10  | 99.05±0.18  | 99.14±0.06  |
| VGG16      | Average Pooling  | NC Ratio          | Low                  | 99.25±0.14  | 99.08±0.28  | 99.17±0.14  |
| VGG16      | Concatenation    | NC Ratio          | Low                  | 98.98±0.38  | 99.29±0.53  | 99.13±0.07  |
| VGG16      | Max Pooling      | NC Ratio          | Low                  | 99.19±0.06  | 99.27±0.12  | 99.23±0.03  |
| VGG16      | Weighted Average | NC Ratio          | Low                  | 99.24±0.21  | 99.08±0.27  | 99.16±0.04  |
| VGG16      | Attention        | Chromatin Density | Densely              | 97.68±0.42  | 96.85±0.70  | 97.26±0.15  |
| VGG16      | Average Pooling  | Chromatin Density | Densely              | 97.83±0.38  | 96.65±0.68  | 97.23±0.25  |
| VGG16      | Concatenation    | Chromatin Density | Densely              | 97.94±0.59  | 96.51±0.97  | 97.22±0.30  |
| VGG16      | Max Pooling      | Chromatin Density | Densely              | 98.19±0.31  | 96.34±0.58  | 97.25±0.14  |
| VGG16      | Weighted Average | Chromatin Density | Densely              | 98.28±0.19  | 96.18±0.17  | 97.22±0.18  |
| VGG16      | Attention        | Chromatin Density | Loosely              | 71.75±3.27  | 77.47±4.29  | 74.35±0.39  |
| VGG16      | Average Pooling  | Chromatin Density | Loosely              | 70.82±3.40  | 78.98±3.84  | 74.57±1.70  |
| VGG16      | Concatenation    | Chromatin Density | Loosely              | 70.54±4.66  | 80.02±6.06  | 74.72±1.91  |
| VGG16      | Max Pooling      | Chromatin Density | Loosely              | 69.85±2.45  | 82.58±3.10  | 75.60±0.19  |
| VGG16      | Weighted Average | Chromatin Density | Loosely              | 69.07±1.41  | 83.51±1.86  | 75.60±1.60  |
| VGG16      | Attention        | Cytoplasm Texture | Clear                | 97.64±0.79  | 96.99±0.68  | 97.31±0.06  |
| VGG16      | Average Pooling  | Cytoplasm Texture | Clear                | 98.55±0.13  | 96.39±0.36  | 97.46±0.13  |
| VGG16      | Concatenation    | Cytoplasm Texture | Clear                | 98.21±0.32  | 96.60±0.45  | 97.40±0.08  |
| VGG16      | Max Pooling      | Cytoplasm Texture | Clear                | 98.52±0.53  | 96.23±0.74  | 97.36±0.27  |
| VGG16      | Weighted Average | Cytoplasm Texture | Clear                | 98.43±0.60  | 96.34±0.99  | 97.37±0.27  |
| VGG16      | Attention        | Cytoplasm Texture | Frosted              | 88.80±1.87  | 90.94±3.13  | 89.80±0.55  |
| VGG16      | Average Pooling  | Cytoplasm Texture | Frosted              | 87.23±1.05  | 94.53±0.50  | 90.73±0.40  |
| VGG16      | Concatenation    | Cytoplasm Texture | Frosted              | 87.73±1.26  | 93.23±1.24  | 90.38±0.12  |
| VGG16      | Max Pooling      | Cytoplasm Texture | Frosted              | 86.77±2.05  | 94.43±2.05  | 90.40±0.87  |
| VGG16      | Weighted Average | Cytoplasm Texture | Frosted              | 87.11±2.72  | 94.06±2.32  | 90.40±0.71  |
| VGG16      | Attention        | Cytoplasm Color   | Blue                 | 86.49±3.47  | 83.30±4.52  | 84.71±0.65  |
| VGG16      | Average Pooling  | Cytoplasm Color   | Blue                 | 86.87±0.30  | 83.98±1.43  | 85.39±0.59  |
| VGG16      | Concatenation    | Cytoplasm Color   | Blue                 | 82.68±0.47  | 88.36±1.40  | 85.42±0.63  |
| VGG16      | Max Pooling      | Cytoplasm Color   | Blue                 | 86.29±3.37  | 83.07±3.93  | 84.53±0.48  |
| VGG16      | Weighted Average | Cytoplasm Color   | Blue                 | 81.82±3.80  | 87.45±5.69  | 84.34±0.47  |
| VGG16      | Attention        | Cytoplasm Color   | Light Blue           | 99.41±0.10  | 98.91±0.08  | 99.16±0.05  |
| VGG16      | Average Pooling  | Cytoplasm Color   | Light Blue           | 99.54±0.12  | 99.04±0.05  | 99.29±0.04  |
| VGG16      | Concatenation    | Cytoplasm Color   | Light Blue           | 99.25±0.06  | 99.02±0.02  | 99.14±0.03  |
| VGG16      | Max Pooling      | Cytoplasm Color   | Light Blue           | 99.34±0.20  | 99.02±0.15  | 99.18±0.06  |
| VGG16      | Weighted Average | Cytoplasm Color   | Light Blue           | 99.27±0.04  | 99.05±0.14  | 99.16±0.07  |
| VGG16      | Attention        | Cytoplasm Color   | Purple Blue          | 78.88±3.76  | 84.71±6.12  | 81.47±1.00  |
| VGG16      | Average Pooling  | Cytoplasm Color   | Purple Blue          | 79.63±1.06  | 85.78±0.83  | 82.59±0.41  |
| VGG16      | Concatenation    | Cytoplasm Color   | Purple Blue          | 83.20±1.09  | 77.06±1.51  | 80.00±0.54  |
| VGG16      | Max Pooling      | Cytoplasm Color   | Purple Blue          | 78.54±3.48  | 83.43±6.80  | 80.66±1.74  |
| VGG16      | Weighted Average | Cytoplasm Color   | Purple Blue          | 83.51±6.28  | 75.98±8.80  | 79.00±2.50  |
| VGG16      | Attention        | Cytoplasm Vacuole | No                   | 98.42±0.07  | 99.03±0.05  | 98.73±0.04  |
| VGG16      | Average Pooling  | Cytoplasm Vacuole | No                   | 98.48±0.16  | 98.94±0.08  | 98.71±0.04  |
| VGG16      | Concatenation    | Cytoplasm Vacuole | No                   | 98.51±0.07  | 98.97±0.05  | 98.74±0.02  |
| VGG16      | Max Pooling      | Cytoplasm Vacuole | No                   | 98.51±0.04  | 99.00±0.02  | 98.75±0.02  |
| VGG16      | Weighted Average | Cytoplasm Vacuole | No                   | 98.53±0.06  | 98.83±0.08  | 98.68±0.01  |
| VGG16      | Attention        | Cytoplasm Vacuole | Yes                  | 87.83±0.56  | 81.50±0.79  | 84.54±0.54  |
| VGG16      | Average Pooling  | Cytoplasm Vacuole | Yes                  | 86.92±0.62  | 82.18±1.90  | 84.47±0.74  |
| VGG16      | Concatenation    | Cytoplasm Vacuole | Yes                  | 87.34±0.42  | 82.59±0.87  | 84.89±0.29  |
| VGG16      | Max Pooling      | Cytoplasm Vacuole | Yes                  | 87.59±0.24  | 82.59±0.44  | 85.01±0.32  |
| VGG16      | Weighted Average | Cytoplasm Vacuole | Yes                  | 85.91±0.73  | 82.86±0.75  | 84.35±0.06  |
| VGG16      | Attention        | Granularity       | No                   | 99.38±0.11  | 99.34±0.29  | 99.36±0.18  |
| VGG16      | Average Pooling  | Granularity       | No                   | 99.42±0.07  | 99.55±0.13  | 99.49±0.09  |
| VGG16      | Concatenation    | Granularity       | No                   | 99.51±0.30  | 99.34±0.17  | 99.42±0.12  |
| VGG16      | Max Pooling      | Granularity       | No                   | 99.46±0.17  | 99.30±0.26  | 99.38±0.06  |
| VGG16      | Weighted Average | Granularity       | No                   | 99.30±0.07  | 99.46±0.17  | 99.38±0.11  |
| VGG16      | Attention        | Granularity       | Yes                  | 99.77±0.10  | 99.78±0.04  | 99.77±0.06  |
| VGG16      | Average Pooling  | Granularity       | Yes                  | 99.84±0.05  | 99.80±0.02  | 99.82±0.03  |
| VGG16      | Concatenation    | Granularity       | Yes                  | 99.77±0.06  | 99.83±0.11  | 99.80±0.04  |
| VGG16      | Max Pooling      | Granularity       | Yes                  | 99.75±0.09  | 99.81±0.06  | 99.78±0.02  |
| VGG16      | Weighted Average | Granularity       | Yes                  | 99.81±0.06  | 99.75±0.02  | 99.78±0.04  |
| VGG16      | Attention        | Granule Color     | Nil                  | 99.38±0.11  | 99.38±0.23  | 99.38±0.15  |
| VGG16      | Average Pooling  | Granule Color     | Nil                  | 99.38±0.11  | 99.55±0.07  | 99.46±0.03  |
| VGG16      | Concatenation    | Granule Color     | Nil                  | 99.47±0.28  | 99.42±0.17  | 99.44±0.10  |
| VGG16      | Max Pooling      | Granule Color     | Nil                  | 99.42±0.06  | 99.30±0.26  | 99.36±0.12  |
| VGG16      | Weighted Average | Granule Color     | Nil                  | 99.26±0.11  | 99.55±0.07  | 99.40±0.07  |
| VGG16      | Attention        | Granule Color     | Pink                 | 98.21±0.41  | 99.53±0.27  | 98.86±0.14  |
| VGG16      | Average Pooling  | Granule Color     | Pink                 | 98.43±0.23  | 99.43±0.19  | 98.93±0.03  |
| VGG16      | Concatenation    | Granule Color     | Pink                 | 98.69±0.24  | 99.33±0.30  | 99.01±0.10  |
| VGG16      | Max Pooling      | Granule Color     | Pink                 | 98.66±0.29  | 99.06±0.29  | 98.86±0.03  |
| VGG16      | Weighted Average | Granule Color     | Pink                 | 98.76±0.29  | 99.22±0.44  | 98.99±0.20  |
| VGG16      | Attention        | Granule Color     | Purple               | 99.18±0.76  | 95.45±0.65  | 97.28±0.12  |
| VGG16      | Average Pooling  | Granule Color     | Purple               | 98.99±0.95  | 95.63±0.29  | 97.28±0.31  |
| VGG16      | Concatenation    | Granule Color     | Purple               | 97.93±0.85  | 96.52±0.89  | 97.22±0.38  |
| VGG16      | Max Pooling      | Granule Color     | Purple               | 97.58±0.71  | 96.79±0.65  | 97.18±0.12  |
| VGG16      | Weighted Average | Granule Color     | Purple               | 98.03±1.19  | 96.61±0.75  | 97.31±0.43  |
| VGG16      | Attention        | Granule Color     | Red                  | 99.86±0.11  | 99.93±0.12  | 99.89±0.00  |
| VGG16      | Average Pooling  | Granule Color     | Red                  | 99.86±0.11  | 100.00±0.00 | 99.93±0.06  |
| VGG16      | Concatenation    | Granule Color     | Red                  | 99.89±0.10  | 99.82±0.06  | 99.86±0.06  |
| VGG16      | Max Pooling      | Granule Color     | Red                  | 99.86±0.11  | 99.86±0.06  | 99.86±0.03  |
| VGG16      | Weighted Average | Granule Color     | Red                  | 100.00±0.00 | 99.82±0.06  | 99.91±0.03  |
| VGG16      | Attention        | Granule Type      | Coarse               | 98.86±0.45  | 99.71±0.27  | 99.28±0.13  |
| VGG16      | Average Pooling  | Granule Type      | Coarse               | 98.95±0.30  | 99.71±0.00  | 99.33±0.15  |
| VGG16      | Concatenation    | Granule Type      | Coarse               | 98.58±0.68  | 99.71±0.27  | 99.14±0.22  |
| VGG16      | Max Pooling      | Granule Type      | Coarse               | 98.49±0.39  | 99.90±0.15  | 99.19±0.20  |
| VGG16      | Weighted Average | Granule Type      | Coarse               | 98.58±0.26  | 99.81±0.15  | 99.19±0.15  |
| VGG16      | Attention        | Granule Type      | Nil                  | 99.38±0.11  | 99.30±0.17  | 99.34±0.09  |
| VGG16      | Average Pooling  | Granule Type      | Nil                  | 99.38±0.11  | 99.42±0.07  | 99.40±0.03  |
| VGG16      | Concatenation    | Granule Type      | Nil                  | 99.47±0.28  | 99.30±0.17  | 99.38±0.10  |
| VGG16      | Max Pooling      | Granule Type      | Nil                  | 99.38±0.11  | 99.18±0.26  | 99.28±0.14  |
| VGG16      | Weighted Average | Granule Type      | Nil                  | 99.26±0.11  | 99.38±0.11  | 99.32±0.11  |
| VGG16      | Attention        | Granule Type      | Round                | 99.78±0.10  | 99.93±0.12  | 99.86±0.03  |
| VGG16      | Average Pooling  | Granule Type      | Round                | 99.78±0.10  | 100.00±0.00 | 99.89±0.05  |
| VGG16      | Concatenation    | Granule Type      | Round                | 99.78±0.10  | 99.86±0.06  | 99.82±0.08  |
| VGG16      | Max Pooling      | Granule Type      | Round                | 99.75±0.11  | 99.89±0.00  | 99.82±0.06  |
| VGG16      | Weighted Average | Granule Type      | Round                | 99.89±0.00  | 99.86±0.12  | 99.87±0.06  |
| VGG16      | Attention        | Granule Type      | Small                | 99.57±0.21  | 99.21±0.18  | 99.39±0.05  |
| VGG16      | Average Pooling  | Granule Type      | Small                | 99.70±0.09  | 99.21±0.09  | 99.46±0.00  |
| VGG16      | Concatenation    | Granule Type      | Small                | 99.64±0.10  | 99.31±0.09  | 99.47±0.03  |
| VGG16      | Max Pooling      | Granule Type      | Small                | 99.64±0.05  | 99.18±0.05  | 99.41±0.05  |
| VGG16      | Weighted Average | Granule Type      | Small                | 99.67±0.11  | 99.18±0.11  | 99.42±0.05  |
| ResNet50   | Attention        | Cell Size         | Big                  | 87.28±0.53  | 84.49±1.20  | 85.85±0.39  |
| ResNet50   | Average Pooling  | Cell Size         | Big                  | 84.94±2.65  | 88.30±3.02  | 86.52±0.11  |
| ResNet50   | Concatenation    | Cell Size         | Big                  | 85.82±1.49  | 86.76±2.55  | 86.25±0.52  |
| ResNet50   | Max Pooling      | Cell Size         | Big                  | 86.32±2.81  | 85.49±5.28  | 85.75±1.17  |
| ResNet50   | Weighted Average | Cell Size         | Big                  | 85.17±1.82  | 88.01±1.99  | 86.54±0.03  |
| ResNet50   | Attention        | Cell Size         | Small                | 81.78±0.99  | 84.95±0.93  | 83.32±0.16  |
| ResNet50   | Average Pooling  | Cell Size         | Small                | 85.14±2.71  | 80.67±4.79  | 82.71±1.36  |
| ResNet50   | Concatenation    | Cell Size         | Small                | 83.69±2.25  | 82.41±2.69  | 82.99±0.35  |
| ResNet50   | Max Pooling      | Cell Size         | Small                | 82.85±4.73  | 83.15±5.19  | 82.77±0.40  |
| ResNet50   | Weighted Average | Cell Size         | Small                | 84.79±1.64  | 81.19±3.10  | 82.90±0.82  |
| ResNet50   | Attention        | Cell Shape        | Irregular            | 89.98±0.94  | 82.38±1.08  | 86.00±0.32  |
| ResNet50   | Average Pooling  | Cell Shape        | Irregular            | 88.86±2.66  | 83.86±3.20  | 86.21±0.41  |
| ResNet50   | Concatenation    | Cell Shape        | Irregular            | 85.65±4.99  | 85.67±4.61  | 85.45±0.44  |
| ResNet50   | Max Pooling      | Cell Shape        | Irregular            | 86.61±2.98  | 86.86±2.95  | 86.65±0.09  |
| ResNet50   | Weighted Average | Cell Shape        | Irregular            | 87.30±4.45  | 85.62±3.40  | 86.31±0.50  |
| ResNet50   | Attention        | Cell Shape        | Round                | 94.98±0.28  | 97.32±0.31  | 96.14±0.08  |
| ResNet50   | Average Pooling  | Cell Shape        | Round                | 95.38±0.84  | 96.89±0.96  | 96.12±0.06  |
| ResNet50   | Concatenation    | Cell Shape        | Round                | 95.84±1.20  | 95.66±1.89  | 95.73±0.37  |
| ResNet50   | Max Pooling      | Cell Shape        | Round                | 96.17±0.79  | 96.03±1.17  | 96.09±0.20  |
| ResNet50   | Weighted Average | Cell Shape        | Round                | 95.84±0.89  | 96.26±1.64  | 96.04±0.38  |
| ResNet50   | Attention        | Nucleus Shape     | Irregular            | 65.12±1.02  | 70.96±5.36  | 67.81±1.82  |
| ResNet50   | Average Pooling  | Nucleus Shape     | Irregular            | 65.23±0.81  | 70.58±2.98  | 67.78±1.58  |
| ResNet50   | Concatenation    | Nucleus Shape     | Irregular            | 62.41±3.42  | 73.11±4.04  | 67.18±0.85  |
| ResNet50   | Max Pooling      | Nucleus Shape     | Irregular            | 69.00±1.78  | 61.74±4.04  | 65.07±1.50  |
| ResNet50   | Weighted Average | Nucleus Shape     | Irregular            | 67.92±3.32  | 61.87±4.38  | 64.60±1.76  |
| ResNet50   | Attention        | Nucleus Shape     | Segmented-Bilobed    | 83.37±2.30  | 78.54±3.26  | 80.81±0.81  |
| ResNet50   | Average Pooling  | Nucleus Shape     | Segmented-Bilobed    | 78.93±2.16  | 83.83±3.41  | 81.24±0.40  |
| ResNet50   | Concatenation    | Nucleus Shape     | Segmented-Bilobed    | 81.13±2.86  | 83.28±1.39  | 82.15±0.77  |
| ResNet50   | Max Pooling      | Nucleus Shape     | Segmented-Bilobed    | 81.41±2.27  | 79.53±3.21  | 80.39±0.73  |
| ResNet50   | Weighted Average | Nucleus Shape     | Segmented-Bilobed    | 83.00±2.11  | 76.96±1.30  | 79.84±0.43  |
| ResNet50   | Attention        | Nucleus Shape     | Segmented-Multilobed | 79.56±3.10  | 65.15±6.27  | 71.38±2.73  |
| ResNet50   | Average Pooling  | Nucleus Shape     | Segmented-Multilobed | 80.99±9.33  | 64.67±8.32  | 71.10±2.11  |
| ResNet50   | Concatenation    | Nucleus Shape     | Segmented-Multilobed | 79.06±3.32  | 68.66±5.00  | 73.31±1.60  |
| ResNet50   | Max Pooling      | Nucleus Shape     | Segmented-Multilobed | 74.40±1.83  | 72.17±1.22  | 73.25±1.01  |
| ResNet50   | Weighted Average | Nucleus Shape     | Segmented-Multilobed | 70.34±6.30  | 76.40±6.58  | 72.80±0.54  |
| ResNet50   | Attention        | Nucleus Shape     | Unsegmented-Band     | 81.26±0.86  | 92.28±0.42  | 86.42±0.64  |
| ResNet50   | Average Pooling  | Nucleus Shape     | Unsegmented-Band     | 85.36±0.51  | 88.64±0.60  | 86.97±0.05  |
| ResNet50   | Concatenation    | Nucleus Shape     | Unsegmented-Band     | 85.77±2.68  | 87.34±2.85  | 86.48±0.14  |
| ResNet50   | Max Pooling      | Nucleus Shape     | Unsegmented-Band     | 83.24±2.42  | 89.42±1.70  | 86.18±0.80  |
| ResNet50   | Weighted Average | Nucleus Shape     | Unsegmented-Band     | 84.77±4.82  | 87.65±4.43  | 85.99±0.56  |
| ResNet50   | Attention        | Nucleus Shape     | Unsegmented-Indented | 84.74±4.15  | 83.10±3.15  | 83.79±0.40  |
| ResNet50   | Average Pooling  | Nucleus Shape     | Unsegmented-Indented | 89.86±0.35  | 81.27±0.24  | 85.35±0.16  |
| ResNet50   | Concatenation    | Nucleus Shape     | Unsegmented-Indented | 83.88±4.65  | 80.89±5.81  | 82.10±1.03  |
| ResNet50   | Max Pooling      | Nucleus Shape     | Unsegmented-Indented | 83.37±3.71  | 85.24±1.28  | 84.24±1.34  |
| ResNet50   | Weighted Average | Nucleus Shape     | Unsegmented-Indented | 83.48±1.90  | 86.24±0.97  | 84.82±0.54  |
| ResNet50   | Attention        | Nucleus Shape     | Unsegmented-Round    | 86.63±3.27  | 87.65±4.14  | 87.02±0.59  |
| ResNet50   | Average Pooling  | Nucleus Shape     | Unsegmented-Round    | 87.83±0.33  | 90.71±0.63  | 89.25±0.21  |
| ResNet50   | Concatenation    | Nucleus Shape     | Unsegmented-Round    | 89.50±2.28  | 83.39±5.16  | 86.21±1.63  |
| ResNet50   | Max Pooling      | Nucleus Shape     | Unsegmented-Round    | 89.49±1.39  | 86.67±6.07  | 87.93±2.42  |
| ResNet50   | Weighted Average | Nucleus Shape     | Unsegmented-Round    | 88.41±1.03  | 88.96±3.03  | 88.65±1.13  |
| ResNet50   | Attention        | NC Ratio          | High                 | 93.40±2.02  | 93.60±0.85  | 93.48±0.68  |
| ResNet50   | Average Pooling  | NC Ratio          | High                 | 94.72±2.58  | 92.62±1.40  | 93.63±0.71  |
| ResNet50   | Concatenation    | NC Ratio          | High                 | 94.07±3.15  | 93.24±3.17  | 93.58±0.47  |
| ResNet50   | Max Pooling      | NC Ratio          | High                 | 96.30±0.31  | 92.53±1.72  | 94.37±0.75  |
| ResNet50   | Weighted Average | NC Ratio          | High                 | 88.01±7.14  | 96.00±1.50  | 91.66±3.33  |
| ResNet50   | Attention        | NC Ratio          | Low                  | 99.12±0.11  | 99.08±0.31  | 99.10±0.11  |
| ResNet50   | Average Pooling  | NC Ratio          | Low                  | 98.99±0.19  | 99.28±0.38  | 99.13±0.12  |
| ResNet50   | Concatenation    | NC Ratio          | Low                  | 99.07±0.43  | 99.17±0.48  | 99.12±0.07  |
| ResNet50   | Max Pooling      | NC Ratio          | Low                  | 98.98±0.23  | 99.51±0.05  | 99.24±0.09  |
| ResNet50   | Weighted Average | NC Ratio          | Low                  | 99.44±0.20  | 98.10±1.32  | 98.76±0.57  |
| ResNet50   | Attention        | Chromatin Density | Densely              | 97.77±1.02  | 96.60±0.91  | 97.17±0.15  |
| ResNet50   | Average Pooling  | Chromatin Density | Densely              | 98.19±0.45  | 96.44±0.75  | 97.31±0.16  |
| ResNet50   | Concatenation    | Chromatin Density | Densely              | 97.83±0.54  | 96.63±0.55  | 97.23±0.02  |
| ResNet50   | Max Pooling      | Chromatin Density | Densely              | 97.86±0.54  | 96.67±0.78  | 97.26±0.18  |
| ResNet50   | Weighted Average | Chromatin Density | Densely              | 97.60±0.78  | 96.93±1.21  | 97.26±0.24  |
| ResNet50   | Attention        | Chromatin Density | Loosely              | 70.49±2.87  | 78.28±10.34 | 73.77±3.47  |
| ResNet50   | Average Pooling  | Chromatin Density | Loosely              | 70.58±3.20  | 82.58±4.54  | 75.96±0.18  |
| ResNet50   | Concatenation    | Chromatin Density | Loosely              | 70.68±1.91  | 78.98±5.40  | 74.47±1.26  |
| ResNet50   | Max Pooling      | Chromatin Density | Loosely              | 71.12±3.39  | 79.21±5.52  | 74.75±1.31  |
| ResNet50   | Weighted Average | Chromatin Density | Loosely              | 72.57±5.44  | 76.54±7.98  | 74.04±0.90  |
| ResNet50   | Attention        | Cytoplasm Texture | Clear                | 98.57±0.30  | 95.93±0.59  | 97.23±0.16  |
| ResNet50   | Average Pooling  | Cytoplasm Texture | Clear                | 98.03±0.37  | 96.58±0.29  | 97.30±0.15  |
| ResNet50   | Concatenation    | Cytoplasm Texture | Clear                | 98.45±0.28  | 96.11±0.51  | 97.26±0.24  |
| ResNet50   | Max Pooling      | Cytoplasm Texture | Clear                | 98.58±0.70  | 96.04±0.97  | 97.29±0.19  |
| ResNet50   | Weighted Average | Cytoplasm Texture | Clear                | 98.00±1.11  | 96.73±0.68  | 97.35±0.26  |
| ResNet50   | Attention        | Cytoplasm Texture | Frosted              | 85.87±1.59  | 94.64±1.17  | 90.02±0.37  |
| ResNet50   | Average Pooling  | Cytoplasm Texture | Frosted              | 87.59±0.83  | 92.55±1.45  | 89.99±0.62  |
| ResNet50   | Concatenation    | Cytoplasm Texture | Frosted              | 86.33±1.48  | 94.17±1.09  | 90.07±0.80  |
| ResNet50   | Max Pooling      | Cytoplasm Texture | Frosted              | 86.27±2.53  | 94.64±2.68  | 90.20±0.42  |
| ResNet50   | Weighted Average | Cytoplasm Texture | Frosted              | 88.12±1.72  | 92.34±4.37  | 90.11±1.36  |
| ResNet50   | Attention        | Cytoplasm Color   | Blue                 | 85.20±2.84  | 85.34±4.66  | 85.15±1.03  |
| ResNet50   | Average Pooling  | Cytoplasm Color   | Blue                 | 82.57±2.90  | 89.42±3.11  | 85.79±1.23  |
| ResNet50   | Concatenation    | Cytoplasm Color   | Blue                 | 86.64±1.96  | 80.88±5.93  | 83.51±2.43  |
| ResNet50   | Max Pooling      | Cytoplasm Color   | Blue                 | 82.05±4.92  | 88.89±6.49  | 85.03±0.56  |
| ResNet50   | Weighted Average | Cytoplasm Color   | Blue                 | 84.51±1.06  | 86.39±2.38  | 85.42±0.75  |
| ResNet50   | Attention        | Cytoplasm Color   | Light Blue           | 99.28±0.15  | 99.15±0.13  | 99.22±0.01  |
| ResNet50   | Average Pooling  | Cytoplasm Color   | Light Blue           | 99.42±0.18  | 99.15±0.12  | 99.29±0.04  |
| ResNet50   | Concatenation    | Cytoplasm Color   | Light Blue           | 99.05±0.30  | 99.27±0.18  | 99.16±0.07  |
| ResNet50   | Max Pooling      | Cytoplasm Color   | Light Blue           | 99.54±0.08  | 99.04±0.02  | 99.29±0.04  |
| ResNet50   | Weighted Average | Cytoplasm Color   | Light Blue           | 99.19±0.09  | 99.21±0.02  | 99.20±0.05  |
| ResNet50   | Attention        | Cytoplasm Color   | Purple Blue          | 81.29±5.14  | 81.08±6.16  | 80.88±0.92  |
| ResNet50   | Average Pooling  | Cytoplasm Color   | Purple Blue          | 84.36±2.75  | 76.57±5.54  | 80.16±3.03  |
| ResNet50   | Concatenation    | Cytoplasm Color   | Purple Blue          | 78.00±4.34  | 83.14±1.97  | 80.39±1.53  |
| ResNet50   | Max Pooling      | Cytoplasm Color   | Purple Blue          | 83.36±6.32  | 75.59±9.14  | 78.70±1.84  |
| ResNet50   | Weighted Average | Cytoplasm Color   | Purple Blue          | 82.80±2.39  | 80.20±1.77  | 81.44±0.40  |
| ResNet50   | Attention        | Cytoplasm Vacuole | No                   | 98.39±0.20  | 98.98±0.13  | 98.68±0.04  |
| ResNet50   | Average Pooling  | Cytoplasm Vacuole | No                   | 98.41±0.10  | 99.02±0.03  | 98.71±0.04  |
| ResNet50   | Concatenation    | Cytoplasm Vacuole | No                   | 98.56±0.07  | 98.87±0.04  | 98.71±0.02  |
| ResNet50   | Max Pooling      | Cytoplasm Vacuole | No                   | 98.37±0.29  | 99.07±0.11  | 98.71±0.09  |
| ResNet50   | Weighted Average | Cytoplasm Vacuole | No                   | 98.54±0.11  | 98.97±0.10  | 98.75±0.03  |
| ResNet50   | Attention        | Cytoplasm Vacuole | Yes                  | 87.30±1.08  | 81.09±2.45  | 84.05±0.82  |
| ResNet50   | Average Pooling  | Cytoplasm Vacuole | Yes                  | 87.68±0.28  | 81.36±1.15  | 84.40±0.60  |
| ResNet50   | Concatenation    | Cytoplasm Vacuole | Yes                  | 86.30±0.27  | 83.13±0.87  | 84.68±0.33  |
| ResNet50   | Max Pooling      | Cytoplasm Vacuole | Yes                  | 88.16±0.84  | 80.82±3.46  | 84.29±1.52  |
| ResNet50   | Weighted Average | Cytoplasm Vacuole | Yes                  | 87.39±0.96  | 82.86±1.36  | 85.05±0.48  |
| ResNet50   | Attention        | Granularity       | No                   | 99.42±0.17  | 99.18±0.24  | 99.30±0.18  |
| ResNet50   | Average Pooling  | Granularity       | No                   | 99.34±0.13  | 99.30±0.17  | 99.32±0.10  |
| ResNet50   | Concatenation    | Granularity       | No                   | 99.34±0.17  | 99.26±0.30  | 99.30±0.09  |
| ResNet50   | Max Pooling      | Granularity       | No                   | 99.34±0.17  | 99.30±0.24  | 99.32±0.20  |
| ResNet50   | Weighted Average | Granularity       | No                   | 99.14±0.00  | 99.38±0.30  | 99.26±0.15  |
| ResNet50   | Attention        | Granularity       | Yes                  | 99.71±0.08  | 99.80±0.06  | 99.75±0.06  |
| ResNet50   | Average Pooling  | Granularity       | Yes                  | 99.75±0.06  | 99.77±0.05  | 99.76±0.03  |
| ResNet50   | Concatenation    | Granularity       | Yes                  | 99.74±0.11  | 99.77±0.06  | 99.75±0.03  |
| ResNet50   | Max Pooling      | Granularity       | Yes                  | 99.75±0.08  | 99.77±0.06  | 99.76±0.07  |
| ResNet50   | Weighted Average | Granularity       | Yes                  | 99.78±0.11  | 99.69±0.00  | 99.74±0.05  |
| ResNet50   | Attention        | Granule Color     | Nil                  | 99.55±0.07  | 99.26±0.30  | 99.40±0.17  |
| ResNet50   | Average Pooling  | Granule Color     | Nil                  | 99.26±0.20  | 99.34±0.17  | 99.30±0.12  |
| ResNet50   | Concatenation    | Granule Color     | Nil                  | 99.34±0.06  | 99.26±0.30  | 99.30±0.13  |
| ResNet50   | Max Pooling      | Granule Color     | Nil                  | 99.34±0.13  | 99.38±0.30  | 99.36±0.18  |
| ResNet50   | Weighted Average | Granule Color     | Nil                  | 99.26±0.00  | 99.34±0.29  | 99.30±0.14  |
| ResNet50   | Attention        | Granule Color     | Pink                 | 98.17±0.14  | 99.63±0.14  | 98.90±0.09  |
| ResNet50   | Average Pooling  | Granule Color     | Pink                 | 98.92±0.05  | 98.92±0.44  | 98.92±0.20  |
| ResNet50   | Concatenation    | Granule Color     | Pink                 | 98.50±0.31  | 99.29±0.28  | 98.89±0.08  |
| ResNet50   | Max Pooling      | Granule Color     | Pink                 | 98.43±0.45  | 99.36±0.29  | 98.89±0.23  |
| ResNet50   | Weighted Average | Granule Color     | Pink                 | 98.53±0.05  | 99.29±0.09  | 98.91±0.05  |
| ResNet50   | Attention        | Granule Color     | Purple               | 99.08±0.53  | 95.63±0.14  | 97.32±0.28  |
| ResNet50   | Average Pooling  | Granule Color     | Purple               | 97.68±0.73  | 97.33±0.25  | 97.50±0.30  |
| ResNet50   | Concatenation    | Granule Color     | Purple               | 98.46±0.37  | 96.52±0.89  | 97.48±0.28  |
| ResNet50   | Max Pooling      | Granule Color     | Purple               | 98.91±0.91  | 96.43±0.75  | 97.65±0.40  |
| ResNet50   | Weighted Average | Granule Color     | Purple               | 98.54±0.14  | 95.99±0.25  | 97.25±0.08  |
| ResNet50   | Attention        | Granule Color     | Red                  | 99.78±0.00  | 99.86±0.06  | 99.82±0.03  |
| ResNet50   | Average Pooling  | Granule Color     | Red                  | 99.89±0.17  | 99.96±0.06  | 99.93±0.08  |
| ResNet50   | Concatenation    | Granule Color     | Red                  | 99.93±0.06  | 99.93±0.06  | 99.93±0.06  |
| ResNet50   | Max Pooling      | Granule Color     | Red                  | 100.00±0.00 | 99.96±0.06  | 99.98±0.03  |
| ResNet50   | Weighted Average | Granule Color     | Red                  | 99.82±0.11  | 99.96±0.06  | 99.89±0.05  |
| ResNet50   | Attention        | Granule Type      | Coarse               | 98.67±0.66  | 99.33±0.15  | 99.00±0.26  |
| ResNet50   | Average Pooling  | Granule Type      | Coarse               | 98.58±0.26  | 99.90±0.15  | 99.24±0.20  |
| ResNet50   | Concatenation    | Granule Type      | Coarse               | 98.86±0.26  | 99.62±0.15  | 99.23±0.20  |
| ResNet50   | Max Pooling      | Granule Type      | Coarse               | 99.14±0.45  | 99.71±0.27  | 99.43±0.13  |
| ResNet50   | Weighted Average | Granule Type      | Coarse               | 98.95±0.40  | 99.62±0.15  | 99.28±0.26  |
| ResNet50   | Attention        | Granule Type      | Nil                  | 99.50±0.11  | 99.18±0.07  | 99.34±0.03  |
| ResNet50   | Average Pooling  | Granule Type      | Nil                  | 99.26±0.23  | 99.34±0.13  | 99.30±0.17  |
| ResNet50   | Concatenation    | Granule Type      | Nil                  | 99.34±0.06  | 99.14±0.30  | 99.24±0.13  |
| ResNet50   | Max Pooling      | Granule Type      | Nil                  | 99.38±0.20  | 99.26±0.30  | 99.32±0.21  |
| ResNet50   | Weighted Average | Granule Type      | Nil                  | 99.22±0.13  | 99.26±0.30  | 99.24±0.09  |
| ResNet50   | Attention        | Granule Type      | Round                | 99.64±0.06  | 99.89±0.00  | 99.77±0.03  |
| ResNet50   | Average Pooling  | Granule Type      | Round                | 99.82±0.11  | 99.96±0.06  | 99.89±0.05  |
| ResNet50   | Concatenation    | Granule Type      | Round                | 99.82±0.06  | 99.96±0.06  | 99.89±0.00  |
| ResNet50   | Max Pooling      | Granule Type      | Round                | 99.89±0.00  | 99.96±0.06  | 99.93±0.03  |
| ResNet50   | Weighted Average | Granule Type      | Round                | 99.75±0.15  | 99.96±0.06  | 99.86±0.06  |
| ResNet50   | Attention        | Granule Type      | Small                | 99.51±0.09  | 99.31±0.09  | 99.41±0.05  |
| ResNet50   | Average Pooling  | Granule Type      | Small                | 99.67±0.05  | 99.02±0.24  | 99.34±0.14  |
| ResNet50   | Concatenation    | Granule Type      | Small                | 99.44±0.26  | 99.21±0.09  | 99.33±0.09  |
| ResNet50   | Max Pooling      | Granule Type      | Small                | 99.44±0.23  | 99.28±0.23  | 99.36±0.09  |
| ResNet50   | Weighted Average | Granule Type      | Small                | 99.60±0.09  | 99.15±0.05  | 99.38±0.03  |
| ViT-B/16   | Attention        | Cell Size         | Big                  | 83.31±0.94  | 87.75±2.82  | 85.44±0.86  |
| ViT-B/16   | Average Pooling  | Cell Size         | Big                  | 85.61±2.23  | 87.72±3.17  | 86.59±0.43  |
| ViT-B/16   | Concatenation    | Cell Size         | Big                  | 85.70±2.35  | 85.97±3.59  | 85.76±0.58  |
| ViT-B/16   | Max Pooling      | Cell Size         | Big                  | 85.37±4.01  | 86.82±4.62  | 85.92±0.34  |
| ViT-B/16   | Weighted Average | Cell Size         | Big                  | 84.92±1.58  | 88.63±2.04  | 86.71±0.15  |
| ViT-B/16   | Attention        | Cell Size         | Small                | 84.12±2.77  | 78.47±2.12  | 81.14±0.23  |
| ViT-B/16   | Average Pooling  | Cell Size         | Small                | 84.68±2.83  | 81.84±3.91  | 83.13±0.71  |
| ViT-B/16   | Concatenation    | Cell Size         | Small                | 82.97±3.03  | 82.29±4.19  | 82.51±0.68  |
| ViT-B/16   | Max Pooling      | Cell Size         | Small                | 83.88±3.92  | 81.36±7.14  | 82.31±2.02  |
| ViT-B/16   | Weighted Average | Cell Size         | Small                | 85.40±1.86  | 80.69±2.87  | 82.93±0.68  |
| ViT-B/16   | Attention        | Cell Shape        | Irregular            | 83.91±1.88  | 87.67±0.66  | 85.74±0.76  |
| ViT-B/16   | Average Pooling  | Cell Shape        | Irregular            | 86.15±4.41  | 85.29±4.98  | 85.52±0.95  |
| ViT-B/16   | Concatenation    | Cell Shape        | Irregular            | 85.37±2.71  | 86.62±2.83  | 85.92±0.56  |
| ViT-B/16   | Max Pooling      | Cell Shape        | Irregular            | 87.65±1.44  | 85.95±1.57  | 86.78±0.74  |
| ViT-B/16   | Weighted Average | Cell Shape        | Irregular            | 88.05±1.85  | 84.38±4.56  | 86.08±1.52  |
| ViT-B/16   | Attention        | Cell Shape        | Round                | 96.35±0.17  | 95.08±0.70  | 95.71±0.30  |
| ViT-B/16   | Average Pooling  | Cell Shape        | Round                | 95.75±1.31  | 95.87±1.75  | 95.79±0.34  |
| ViT-B/16   | Concatenation    | Cell Shape        | Round                | 96.09±0.77  | 95.62±1.10  | 95.85±0.24  |
| ViT-B/16   | Max Pooling      | Cell Shape        | Round                | 95.93±0.43  | 96.46±0.51  | 96.19±0.21  |
| ViT-B/16   | Weighted Average | Cell Shape        | Round                | 95.52±1.22  | 96.62±0.77  | 96.06±0.25  |
| ViT-B/16   | Attention        | Nucleus Shape     | Irregular            | 64.76±2.02  | 54.55±9.17  | 58.76±4.95  |
| ViT-B/16   | Average Pooling  | Nucleus Shape     | Irregular            | 62.16±4.21  | 68.06±6.02  | 64.68±0.81  |
| ViT-B/16   | Concatenation    | Nucleus Shape     | Irregular            | 65.33±0.36  | 56.82±6.07  | 60.64±3.35  |
| ViT-B/16   | Max Pooling      | Nucleus Shape     | Irregular            | 63.54±0.52  | 71.72±5.95  | 67.29±2.65  |
| ViT-B/16   | Weighted Average | Nucleus Shape     | Irregular            | 62.56±0.80  | 70.20±3.06  | 66.13±1.22  |
| ViT-B/16   | Attention        | Nucleus Shape     | Segmented-Bilobed    | 74.41±3.92  | 80.78±3.36  | 77.35±1.60  |
| ViT-B/16   | Average Pooling  | Nucleus Shape     | Segmented-Bilobed    | 76.31±2.98  | 78.54±3.01  | 77.32±0.32  |
| ViT-B/16   | Concatenation    | Nucleus Shape     | Segmented-Bilobed    | 74.73±4.68  | 80.08±3.01  | 77.16±1.11  |
| ViT-B/16   | Max Pooling      | Nucleus Shape     | Segmented-Bilobed    | 78.76±5.29  | 78.46±5.43  | 78.33±0.15  |
| ViT-B/16   | Weighted Average | Nucleus Shape     | Segmented-Bilobed    | 80.18±6.16  | 74.64±5.85  | 76.95±0.02  |
| ViT-B/16   | Attention        | Nucleus Shape     | Segmented-Multilobed | 72.01±4.44  | 59.57±2.77  | 65.07±1.19  |
| ViT-B/16   | Average Pooling  | Nucleus Shape     | Segmented-Multilobed | 73.43±6.33  | 61.24±7.02  | 66.29±1.86  |
| ViT-B/16   | Concatenation    | Nucleus Shape     | Segmented-Multilobed | 75.84±3.88  | 57.26±10.03 | 64.61±5.38  |
| ViT-B/16   | Max Pooling      | Nucleus Shape     | Segmented-Multilobed | 71.84±3.76  | 65.47±6.64  | 68.20±2.11  |
| ViT-B/16   | Weighted Average | Nucleus Shape     | Segmented-Multilobed | 68.80±4.64  | 68.50±7.44  | 68.24±1.92  |
| ViT-B/16   | Attention        | Nucleus Shape     | Unsegmented-Band     | 82.71±2.91  | 85.70±2.48  | 84.12±0.79  |
| ViT-B/16   | Average Pooling  | Nucleus Shape     | Unsegmented-Band     | 83.55±3.47  | 84.74±4.44  | 84.00±0.61  |
| ViT-B/16   | Concatenation    | Nucleus Shape     | Unsegmented-Band     | 82.74±1.12  | 85.83±2.23  | 84.23±0.49  |
| ViT-B/16   | Max Pooling      | Nucleus Shape     | Unsegmented-Band     | 83.90±3.70  | 85.65±3.45  | 84.65±0.27  |
| ViT-B/16   | Weighted Average | Nucleus Shape     | Unsegmented-Band     | 83.81±4.05  | 85.52±6.35  | 84.43±2.00  |
| ViT-B/16   | Attention        | Nucleus Shape     | Unsegmented-Indented | 84.30±1.66  | 82.65±1.00  | 83.45±0.33  |
| ViT-B/16   | Average Pooling  | Nucleus Shape     | Unsegmented-Indented | 83.72±2.94  | 82.57±4.04  | 83.03±0.61  |
| ViT-B/16   | Concatenation    | Nucleus Shape     | Unsegmented-Indented | 79.06±4.16  | 85.40±3.19  | 81.98±0.76  |
| ViT-B/16   | Max Pooling      | Nucleus Shape     | Unsegmented-Indented | 86.84±2.38  | 81.73±2.06  | 84.17±1.06  |
| ViT-B/16   | Weighted Average | Nucleus Shape     | Unsegmented-Indented | 80.39±0.32  | 84.02±0.44  | 82.17±0.37  |
| ViT-B/16   | Attention        | Nucleus Shape     | Unsegmented-Round    | 85.31±1.68  | 87.98±2.13  | 86.60±1.23  |
| ViT-B/16   | Average Pooling  | Nucleus Shape     | Unsegmented-Round    | 86.76±3.37  | 86.67±2.80  | 86.63±0.39  |
| ViT-B/16   | Concatenation    | Nucleus Shape     | Unsegmented-Round    | 86.28±0.51  | 85.90±1.84  | 86.08±1.00  |
| ViT-B/16   | Max Pooling      | Nucleus Shape     | Unsegmented-Round    | 86.76±1.08  | 87.98±0.87  | 87.36±0.59  |
| ViT-B/16   | Weighted Average | Nucleus Shape     | Unsegmented-Round    | 88.05±1.80  | 82.62±0.91  | 85.24±0.42  |
| ViT-B/16   | Attention        | NC Ratio          | High                 | 95.16±1.09  | 92.44±0.14  | 93.78±0.54  |
| ViT-B/16   | Average Pooling  | NC Ratio          | High                 | 96.00±1.52  | 92.80±2.19  | 94.35±0.39  |
| ViT-B/16   | Concatenation    | NC Ratio          | High                 | 93.16±2.02  | 95.11±0.51  | 94.12±0.86  |
| ViT-B/16   | Max Pooling      | NC Ratio          | High                 | 95.16±1.19  | 94.04±0.93  | 94.59±0.71  |
| ViT-B/16   | Weighted Average | NC Ratio          | High                 | 95.22±0.70  | 93.60±0.85  | 94.40±0.30  |
| ViT-B/16   | Attention        | NC Ratio          | Low                  | 98.96±0.02  | 99.35±0.15  | 99.16±0.08  |
| ViT-B/16   | Average Pooling  | NC Ratio          | Low                  | 99.01±0.30  | 99.46±0.23  | 99.24±0.04  |
| ViT-B/16   | Concatenation    | NC Ratio          | Low                  | 99.33±0.07  | 99.03±0.30  | 99.18±0.13  |
| ViT-B/16   | Max Pooling      | NC Ratio          | Low                  | 99.18±0.13  | 99.34±0.17  | 99.26±0.10  |
| ViT-B/16   | Weighted Average | NC Ratio          | Low                  | 99.12±0.12  | 99.35±0.10  | 99.24±0.04  |
| ViT-B/16   | Attention        | Chromatin Density | Densely              | 97.09±0.23  | 97.01±0.23  | 97.05±0.06  |
| ViT-B/16   | Average Pooling  | Chromatin Density | Densely              | 97.80±0.32  | 97.27±0.79  | 97.53±0.24  |
| ViT-B/16   | Concatenation    | Chromatin Density | Densely              | 97.58±0.94  | 97.16±1.22  | 97.36±0.15  |
| ViT-B/16   | Max Pooling      | Chromatin Density | Densely              | 98.01±0.52  | 96.73±0.58  | 97.36±0.05  |
| ViT-B/16   | Weighted Average | Chromatin Density | Densely              | 97.90±0.47  | 96.55±0.74  | 97.22±0.14  |
| ViT-B/16   | Attention        | Chromatin Density | Loosely              | 71.00±1.06  | 71.54±2.42  | 71.24±0.93  |
| ViT-B/16   | Average Pooling  | Chromatin Density | Loosely              | 75.00±4.71  | 78.51±3.38  | 76.55±0.85  |
| ViT-B/16   | Concatenation    | Chromatin Density | Loosely              | 74.10±5.45  | 76.19±9.57  | 74.56±1.41  |
| ViT-B/16   | Max Pooling      | Chromatin Density | Loosely              | 71.76±2.45  | 80.72±5.24  | 75.83±1.09  |
| ViT-B/16   | Weighted Average | Chromatin Density | Loosely              | 70.49±3.30  | 79.67±4.83  | 74.63±0.36  |
| ViT-B/16   | Attention        | Cytoplasm Texture | Clear                | 97.80±0.79  | 96.77±0.58  | 97.28±0.12  |
| ViT-B/16   | Average Pooling  | Cytoplasm Texture | Clear                | 97.95±0.07  | 97.14±0.26  | 97.54±0.16  |
| ViT-B/16   | Concatenation    | Cytoplasm Texture | Clear                | 98.95±0.31  | 95.72±0.24  | 97.31±0.04  |
| ViT-B/16   | Max Pooling      | Cytoplasm Texture | Clear                | 98.03±0.94  | 96.87±1.06  | 97.44±0.07  |
| ViT-B/16   | Weighted Average | Cytoplasm Texture | Clear                | 98.32±1.07  | 96.52±1.20  | 97.40±0.16  |
| ViT-B/16   | Attention        | Cytoplasm Texture | Frosted              | 88.14±1.55  | 91.61±3.10  | 89.80±0.73  |
| ViT-B/16   | Average Pooling  | Cytoplasm Texture | Frosted              | 89.35±0.86  | 92.19±0.25  | 90.75±0.54  |
| ViT-B/16   | Concatenation    | Cytoplasm Texture | Frosted              | 85.39±0.56  | 96.09±1.18  | 90.42±0.25  |
| ViT-B/16   | Max Pooling      | Cytoplasm Texture | Frosted              | 88.66±3.01  | 92.45±3.71  | 90.42±0.19  |
| ViT-B/16   | Weighted Average | Cytoplasm Texture | Frosted              | 87.70±3.33  | 93.59±4.21  | 90.43±0.53  |
| ViT-B/16   | Attention        | Cytoplasm Color   | Blue                 | 84.26±0.79  | 87.38±0.24  | 85.79±0.45  |
| ViT-B/16   | Average Pooling  | Cytoplasm Color   | Blue                 | 83.31±1.57  | 87.60±2.77  | 85.37±1.08  |
| ViT-B/16   | Concatenation    | Cytoplasm Color   | Blue                 | 83.58±5.32  | 88.59±5.07  | 85.77±0.69  |
| ViT-B/16   | Max Pooling      | Cytoplasm Color   | Blue                 | 83.00±2.63  | 89.49±3.76  | 86.04±0.73  |
| ViT-B/16   | Weighted Average | Cytoplasm Color   | Blue                 | 83.34±3.18  | 87.30±5.25  | 85.11±0.93  |
| ViT-B/16   | Attention        | Cytoplasm Color   | Light Blue           | 99.27±0.48  | 99.18±0.18  | 99.22±0.15  |
| ViT-B/16   | Average Pooling  | Cytoplasm Color   | Light Blue           | 99.52±0.11  | 99.12±0.06  | 99.32±0.03  |
| ViT-B/16   | Concatenation    | Cytoplasm Color   | Light Blue           | 99.48±0.28  | 99.04±0.32  | 99.26±0.08  |
| ViT-B/16   | Max Pooling      | Cytoplasm Color   | Light Blue           | 99.41±0.06  | 99.22±0.17  | 99.32±0.11  |
| ViT-B/16   | Weighted Average | Cytoplasm Color   | Light Blue           | 99.47±0.12  | 99.17±0.23  | 99.32±0.07  |
| ViT-B/16   | Attention        | Cytoplasm Color   | Purple Blue          | 82.77±1.53  | 79.22±3.40  | 80.90±1.30  |
| ViT-B/16   | Average Pooling  | Cytoplasm Color   | Purple Blue          | 82.83±2.60  | 79.41±2.32  | 81.04±1.25  |
| ViT-B/16   | Concatenation    | Cytoplasm Color   | Purple Blue          | 84.68±3.13  | 79.61±9.12  | 81.69±3.72  |
| ViT-B/16   | Max Pooling      | Cytoplasm Color   | Purple Blue          | 85.63±4.53  | 77.45±5.30  | 81.10±1.12  |
| ViT-B/16   | Weighted Average | Cytoplasm Color   | Purple Blue          | 83.42±5.06  | 79.22±4.75  | 81.04±0.71  |
| ViT-B/16   | Attention        | Cytoplasm Vacuole | No                   | 98.65±0.04  | 98.83±0.28  | 98.74±0.12  |
| ViT-B/16   | Average Pooling  | Cytoplasm Vacuole | No                   | 98.54±0.10  | 98.86±0.05  | 98.70±0.02  |
| ViT-B/16   | Concatenation    | Cytoplasm Vacuole | No                   | 98.65±0.02  | 98.84±0.03  | 98.75±0.02  |
| ViT-B/16   | Max Pooling      | Cytoplasm Vacuole | No                   | 98.66±0.07  | 98.83±0.13  | 98.75±0.08  |
| ViT-B/16   | Weighted Average | Cytoplasm Vacuole | No                   | 98.46±0.07  | 98.98±0.11  | 98.72±0.02  |
| ViT-B/16   | Attention        | Cytoplasm Vacuole | Yes                  | 86.18±2.78  | 84.22±0.58  | 85.16±1.08  |
| ViT-B/16   | Average Pooling  | Cytoplasm Vacuole | Yes                  | 86.16±0.35  | 82.99±1.15  | 84.54±0.43  |
| ViT-B/16   | Concatenation    | Cytoplasm Vacuole | Yes                  | 86.21±0.33  | 84.22±0.22  | 85.20±0.21  |
| ViT-B/16   | Max Pooling      | Cytoplasm Vacuole | Yes                  | 86.13±1.37  | 84.35±0.79  | 85.23±0.83  |
| ViT-B/16   | Weighted Average | Cytoplasm Vacuole | Yes                  | 87.39±1.12  | 81.90±0.87  | 84.55±0.05  |
| ViT-B/16   | Attention        | Granularity       | No                   | 99.30±0.07  | 99.51±0.11  | 99.40±0.09  |
| ViT-B/16   | Average Pooling  | Granularity       | No                   | 99.26±0.11  | 99.71±0.07  | 99.49±0.07  |
| ViT-B/16   | Concatenation    | Granularity       | No                   | 99.26±0.11  | 99.46±0.07  | 99.36±0.07  |
| ViT-B/16   | Max Pooling      | Granularity       | No                   | 99.38±0.11  | 99.55±0.07  | 99.46±0.07  |
| ViT-B/16   | Weighted Average | Granularity       | No                   | 99.30±0.13  | 99.75±0.11  | 99.53±0.03  |
| ViT-B/16   | Attention        | Granularity       | Yes                  | 99.83±0.04  | 99.75±0.02  | 99.79±0.03  |
| ViT-B/16   | Average Pooling  | Granularity       | Yes                  | 99.90±0.02  | 99.74±0.04  | 99.82±0.02  |
| ViT-B/16   | Concatenation    | Granularity       | Yes                  | 99.81±0.02  | 99.74±0.04  | 99.77±0.02  |
| ViT-B/16   | Max Pooling      | Granularity       | Yes                  | 99.84±0.02  | 99.78±0.04  | 99.81±0.02  |
| ViT-B/16   | Weighted Average | Granularity       | Yes                  | 99.91±0.04  | 99.75±0.05  | 99.83±0.01  |
| ViT-B/16   | Attention        | Granule Color     | Nil                  | 99.30±0.06  | 99.46±0.17  | 99.38±0.06  |
| ViT-B/16   | Average Pooling  | Granule Color     | Nil                  | 99.18±0.06  | 99.67±0.07  | 99.42±0.03  |
| ViT-B/16   | Concatenation    | Granule Color     | Nil                  | 99.30±0.28  | 99.38±0.23  | 99.34±0.14  |
| ViT-B/16   | Max Pooling      | Granule Color     | Nil                  | 99.38±0.11  | 99.51±0.11  | 99.44±0.06  |
| ViT-B/16   | Weighted Average | Granule Color     | Nil                  | 99.26±0.11  | 99.59±0.13  | 99.42±0.03  |
| ViT-B/16   | Attention        | Granule Color     | Pink                 | 98.59±0.16  | 99.26±0.14  | 98.93±0.12  |
| ViT-B/16   | Average Pooling  | Granule Color     | Pink                 | 98.37±0.26  | 99.46±0.14  | 98.91±0.07  |
| ViT-B/16   | Concatenation    | Granule Color     | Pink                 | 98.63±0.43  | 99.26±0.48  | 98.94±0.21  |
| ViT-B/16   | Max Pooling      | Granule Color     | Pink                 | 98.49±0.18  | 99.19±0.34  | 98.84±0.17  |
| ViT-B/16   | Weighted Average | Granule Color     | Pink                 | 98.76±0.38  | 99.19±0.16  | 98.97±0.19  |
| ViT-B/16   | Attention        | Granule Color     | Purple               | 98.18±0.51  | 96.08±0.29  | 97.12±0.18  |
| ViT-B/16   | Average Pooling  | Granule Color     | Purple               | 99.17±0.50  | 95.37±0.62  | 97.23±0.09  |
| ViT-B/16   | Concatenation    | Granule Color     | Purple               | 98.64±0.89  | 96.35±0.75  | 97.48±0.18  |
| ViT-B/16   | Max Pooling      | Granule Color     | Purple               | 98.46±0.80  | 96.35±0.71  | 97.39±0.63  |
| ViT-B/16   | Weighted Average | Granule Color     | Purple               | 98.27±0.38  | 96.35±1.03  | 97.30±0.55  |
| ViT-B/16   | Attention        | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ViT-B/16   | Average Pooling  | Granule Color     | Red                  | 99.96±0.06  | 99.89±0.17  | 99.93±0.08  |
| ViT-B/16   | Concatenation    | Granule Color     | Red                  | 99.82±0.29  | 100.00±0.00 | 99.91±0.14  |
| ViT-B/16   | Max Pooling      | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ViT-B/16   | Weighted Average | Granule Color     | Red                  | 99.96±0.06  | 100.00±0.00 | 99.98±0.03  |
| ViT-B/16   | Attention        | Granule Type      | Coarse               | 99.24±0.15  | 99.71±0.00  | 99.47±0.08  |
| ViT-B/16   | Average Pooling  | Granule Type      | Coarse               | 99.14±0.26  | 99.52±0.31  | 99.33±0.20  |
| ViT-B/16   | Concatenation    | Granule Type      | Coarse               | 99.14±0.26  | 99.62±0.15  | 99.38±0.08  |
| ViT-B/16   | Max Pooling      | Granule Type      | Coarse               | 99.33±0.15  | 99.81±0.31  | 99.57±0.13  |
| ViT-B/16   | Weighted Average | Granule Type      | Coarse               | 98.76±0.40  | 99.52±0.31  | 99.14±0.13  |
| ViT-B/16   | Attention        | Granule Type      | Nil                  | 99.30±0.06  | 99.38±0.11  | 99.34±0.03  |
| ViT-B/16   | Average Pooling  | Granule Type      | Nil                  | 99.18±0.07  | 99.51±0.00  | 99.34±0.03  |
| ViT-B/16   | Concatenation    | Granule Type      | Nil                  | 99.34±0.29  | 99.22±0.07  | 99.28±0.14  |
| ViT-B/16   | Max Pooling      | Granule Type      | Nil                  | 99.30±0.07  | 99.38±0.11  | 99.34±0.09  |
| ViT-B/16   | Weighted Average | Granule Type      | Nil                  | 99.22±0.06  | 99.63±0.11  | 99.43±0.03  |
| ViT-B/16   | Attention        | Granule Type      | Round                | 99.89±0.00  | 99.96±0.06  | 99.93±0.03  |
| ViT-B/16   | Average Pooling  | Granule Type      | Round                | 99.86±0.06  | 99.93±0.12  | 99.89±0.05  |
| ViT-B/16   | Concatenation    | Granule Type      | Round                | 99.64±0.40  | 100.00±0.00 | 99.82±0.20  |
| ViT-B/16   | Max Pooling      | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ViT-B/16   | Weighted Average | Granule Type      | Round                | 99.86±0.06  | 100.00±0.00 | 99.93±0.03  |
| ViT-B/16   | Attention        | Granule Type      | Small                | 99.64±0.10  | 99.34±0.05  | 99.49±0.03  |
| ViT-B/16   | Average Pooling  | Granule Type      | Small                | 99.67±0.11  | 99.21±0.09  | 99.44±0.03  |
| ViT-B/16   | Concatenation    | Granule Type      | Small                | 99.57±0.19  | 99.18±0.14  | 99.38±0.03  |
| ViT-B/16   | Max Pooling      | Granule Type      | Small                | 99.57±0.14  | 99.25±0.05  | 99.41±0.04  |
| ViT-B/16   | Weighted Average | Granule Type      | Small                | 99.80±0.09  | 99.08±0.14  | 99.44±0.11  |
| ConvNeXt-T | Attention        | Cell Size         | Big                  | 85.49±1.33  | 87.60±2.57  | 86.50±0.55  |
| ConvNeXt-T | Average Pooling  | Cell Size         | Big                  | 89.85±2.05  | 80.65±4.32  | 84.91±1.58  |
| ConvNeXt-T | Concatenation    | Cell Size         | Big                  | 85.52±1.10  | 86.56±0.90  | 86.03±0.43  |
| ConvNeXt-T | Max Pooling      | Cell Size         | Big                  | 85.81±1.05  | 86.07±1.64  | 85.93±0.43  |
| ConvNeXt-T | Weighted Average | Cell Size         | Big                  | 90.03±2.05  | 80.18±4.08  | 84.73±1.42  |
| ConvNeXt-T | Attention        | Cell Size         | Small                | 84.48±2.41  | 81.77±2.53  | 83.04±0.19  |
| ConvNeXt-T | Average Pooling  | Cell Size         | Small                | 79.14±3.04  | 88.72±3.00  | 83.57±0.51  |
| ConvNeXt-T | Concatenation    | Cell Size         | Small                | 83.34±0.74  | 82.08±1.73  | 82.70±0.78  |
| ConvNeXt-T | Max Pooling      | Cell Size         | Small                | 82.96±1.41  | 82.58±1.78  | 82.75±0.42  |
| ConvNeXt-T | Weighted Average | Cell Size         | Small                | 78.78±2.86  | 89.01±3.01  | 83.50±0.39  |
| ConvNeXt-T | Attention        | Cell Shape        | Irregular            | 87.25±3.40  | 87.10±2.91  | 87.08±0.32  |
| ConvNeXt-T | Average Pooling  | Cell Shape        | Irregular            | 88.64±3.29  | 86.76±3.30  | 87.60±0.01  |
| ConvNeXt-T | Concatenation    | Cell Shape        | Irregular            | 87.06±2.41  | 88.33±2.07  | 87.65±0.25  |
| ConvNeXt-T | Max Pooling      | Cell Shape        | Irregular            | 87.06±1.03  | 87.00±0.48  | 87.02±0.28  |
| ConvNeXt-T | Weighted Average | Cell Shape        | Irregular            | 88.66±3.06  | 87.05±3.41  | 87.75±0.16  |
| ConvNeXt-T | Attention        | Cell Shape        | Round                | 96.25±0.78  | 96.22±1.31  | 96.23±0.28  |
| ConvNeXt-T | Average Pooling  | Cell Shape        | Round                | 96.17±0.89  | 96.69±1.23  | 96.42±0.17  |
| ConvNeXt-T | Concatenation    | Cell Shape        | Round                | 96.59±0.56  | 96.14±0.92  | 96.36±0.19  |
| ConvNeXt-T | Max Pooling      | Cell Shape        | Round                | 96.21±0.12  | 96.22±0.36  | 96.21±0.12  |
| ConvNeXt-T | Weighted Average | Cell Shape        | Round                | 96.25±0.92  | 96.69±1.16  | 96.46±0.12  |
| ConvNeXt-T | Attention        | Nucleus Shape     | Irregular            | 66.08±3.99  | 73.48±1.82  | 69.54±2.59  |
| ConvNeXt-T | Average Pooling  | Nucleus Shape     | Irregular            | 67.54±3.72  | 70.83±4.58  | 68.96±0.09  |
| ConvNeXt-T | Concatenation    | Nucleus Shape     | Irregular            | 66.14±1.35  | 69.57±2.33  | 67.81±1.77  |
| ConvNeXt-T | Max Pooling      | Nucleus Shape     | Irregular            | 66.94±3.17  | 72.10±2.22  | 69.36±1.57  |
| ConvNeXt-T | Weighted Average | Nucleus Shape     | Irregular            | 68.23±2.38  | 72.47±2.98  | 70.21±0.22  |
| ConvNeXt-T | Attention        | Nucleus Shape     | Segmented-Bilobed    | 84.50±1.00  | 79.68±1.18  | 82.01±0.78  |
| ConvNeXt-T | Average Pooling  | Nucleus Shape     | Segmented-Bilobed    | 82.95±2.70  | 80.12±3.03  | 81.43±0.26  |
| ConvNeXt-T | Concatenation    | Nucleus Shape     | Segmented-Bilobed    | 82.11±2.25  | 81.44±2.30  | 81.73±0.52  |
| ConvNeXt-T | Max Pooling      | Nucleus Shape     | Segmented-Bilobed    | 81.30±1.28  | 82.80±1.13  | 82.03±0.58  |
| ConvNeXt-T | Weighted Average | Nucleus Shape     | Segmented-Bilobed    | 83.15±1.73  | 80.78±2.96  | 81.89±0.66  |
| ConvNeXt-T | Attention        | Nucleus Shape     | Segmented-Multilobed | 80.01±4.28  | 71.45±6.20  | 75.21±1.92  |
| ConvNeXt-T | Average Pooling  | Nucleus Shape     | Segmented-Multilobed | 76.60±4.30  | 73.37±5.35  | 74.71±0.62  |
| ConvNeXt-T | Concatenation    | Nucleus Shape     | Segmented-Multilobed | 76.31±3.27  | 74.08±1.69  | 75.12±1.07  |
| ConvNeXt-T | Max Pooling      | Nucleus Shape     | Segmented-Multilobed | 80.97±2.83  | 68.98±4.45  | 74.36±1.65  |
| ConvNeXt-T | Weighted Average | Nucleus Shape     | Segmented-Multilobed | 77.90±4.51  | 73.84±5.45  | 75.56±0.55  |
| ConvNeXt-T | Attention        | Nucleus Shape     | Unsegmented-Band     | 84.97±2.84  | 91.55±2.08  | 88.08±0.57  |
| ConvNeXt-T | Average Pooling  | Nucleus Shape     | Unsegmented-Band     | 85.76±2.42  | 90.20±1.73  | 87.89±0.56  |
| ConvNeXt-T | Concatenation    | Nucleus Shape     | Unsegmented-Band     | 86.39±2.11  | 87.95±2.26  | 87.12±0.14  |
| ConvNeXt-T | Max Pooling      | Nucleus Shape     | Unsegmented-Band     | 85.63±1.87  | 89.42±0.39  | 87.48±0.98  |
| ConvNeXt-T | Weighted Average | Nucleus Shape     | Unsegmented-Band     | 85.48±2.91  | 90.25±2.05  | 87.75±0.93  |
| ConvNeXt-T | Attention        | Nucleus Shape     | Unsegmented-Indented | 86.11±2.32  | 87.23±1.17  | 86.65±0.98  |
| ConvNeXt-T | Average Pooling  | Nucleus Shape     | Unsegmented-Indented | 85.23±3.46  | 83.56±4.37  | 84.25±0.90  |
| ConvNeXt-T | Concatenation    | Nucleus Shape     | Unsegmented-Indented | 86.56±2.24  | 83.10±1.97  | 84.76±0.14  |
| ConvNeXt-T | Max Pooling      | Nucleus Shape     | Unsegmented-Indented | 86.89±3.03  | 85.24±1.62  | 86.02±1.01  |
| ConvNeXt-T | Weighted Average | Nucleus Shape     | Unsegmented-Indented | 86.43±2.72  | 83.10±3.75  | 84.64±0.91  |
| ConvNeXt-T | Attention        | Nucleus Shape     | Unsegmented-Round    | 89.66±0.94  | 88.85±1.99  | 89.24±0.64  |
| ConvNeXt-T | Average Pooling  | Nucleus Shape     | Unsegmented-Round    | 88.35±1.47  | 87.43±3.45  | 87.84±1.41  |
| ConvNeXt-T | Concatenation    | Nucleus Shape     | Unsegmented-Round    | 88.00±2.18  | 89.73±2.91  | 88.80±0.49  |
| ConvNeXt-T | Max Pooling      | Nucleus Shape     | Unsegmented-Round    | 89.95±0.65  | 88.85±2.18  | 89.38±0.85  |
| ConvNeXt-T | Weighted Average | Nucleus Shape     | Unsegmented-Round    | 88.10±1.27  | 87.87±3.49  | 87.94±1.52  |
| ConvNeXt-T | Attention        | NC Ratio          | High                 | 97.20±1.07  | 91.73±2.15  | 94.37±0.68  |
| ConvNeXt-T | Average Pooling  | NC Ratio          | High                 | 95.61±0.25  | 92.98±0.79  | 94.28±0.46  |
| ConvNeXt-T | Concatenation    | NC Ratio          | High                 | 96.21±1.21  | 92.18±1.16  | 94.14±0.67  |
| ConvNeXt-T | Max Pooling      | NC Ratio          | High                 | 96.65±0.88  | 92.00±0.89  | 94.26±0.05  |
| ConvNeXt-T | Weighted Average | NC Ratio          | High                 | 96.14±0.62  | 92.80±1.13  | 94.43±0.48  |
| ConvNeXt-T | Attention        | NC Ratio          | Low                  | 98.87±0.29  | 99.63±0.15  | 99.25±0.08  |
| ConvNeXt-T | Average Pooling  | NC Ratio          | Low                  | 99.04±0.11  | 99.41±0.03  | 99.22±0.06  |
| ConvNeXt-T | Concatenation    | NC Ratio          | Low                  | 98.93±0.16  | 99.50±0.17  | 99.21±0.09  |
| ConvNeXt-T | Max Pooling      | NC Ratio          | Low                  | 98.91±0.12  | 99.56±0.12  | 99.23±0.00  |
| ConvNeXt-T | Weighted Average | NC Ratio          | Low                  | 99.01±0.15  | 99.49±0.09  | 99.25±0.06  |
| ConvNeXt-T | Attention        | Chromatin Density | Densely              | 98.00±0.11  | 96.63±0.16  | 97.31±0.13  |
| ConvNeXt-T | Average Pooling  | Chromatin Density | Densely              | 97.79±0.41  | 97.45±0.47  | 97.62±0.03  |
| ConvNeXt-T | Concatenation    | Chromatin Density | Densely              | 97.13±0.73  | 97.18±0.57  | 97.15±0.09  |
| ConvNeXt-T | Max Pooling      | Chromatin Density | Densely              | 97.83±0.18  | 96.80±0.17  | 97.31±0.11  |
| ConvNeXt-T | Weighted Average | Chromatin Density | Densely              | 97.79±0.67  | 97.29±0.57  | 97.53±0.05  |
| ConvNeXt-T | Attention        | Chromatin Density | Loosely              | 71.00±1.20  | 80.72±1.03  | 75.55±1.08  |
| ConvNeXt-T | Average Pooling  | Chromatin Density | Loosely              | 75.99±2.26  | 78.40±4.21  | 77.07±0.82  |
| ConvNeXt-T | Concatenation    | Chromatin Density | Loosely              | 72.38±1.84  | 71.78±7.50  | 71.85±2.78  |
| ConvNeXt-T | Max Pooling      | Chromatin Density | Loosely              | 71.59±1.07  | 78.98±1.77  | 75.09±1.08  |
| ConvNeXt-T | Weighted Average | Chromatin Density | Loosely              | 74.90±2.52  | 78.40±6.81  | 76.39±2.11  |
| ConvNeXt-T | Attention        | Cytoplasm Texture | Clear                | 98.78±0.24  | 96.58±0.49  | 97.67±0.14  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Texture | Clear                | 98.81±0.43  | 96.37±0.47  | 97.57±0.13  |
| ConvNeXt-T | Concatenation    | Cytoplasm Texture | Clear                | 98.51±0.04  | 96.73±0.09  | 97.61±0.05  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Texture | Clear                | 98.80±0.25  | 96.20±0.14  | 97.49±0.06  |
| ConvNeXt-T | Weighted Average | Cytoplasm Texture | Clear                | 98.74±0.39  | 96.50±0.43  | 97.61±0.08  |
| ConvNeXt-T | Attention        | Cytoplasm Texture | Frosted              | 87.94±1.40  | 95.42±0.92  | 91.51±0.34  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Texture | Frosted              | 87.28±1.28  | 95.52±1.67  | 91.20±0.45  |
| ConvNeXt-T | Concatenation    | Cytoplasm Texture | Frosted              | 88.26±0.28  | 94.38±0.14  | 91.22±0.17  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Texture | Frosted              | 86.76±0.33  | 95.52±0.96  | 90.93±0.30  |
| ConvNeXt-T | Weighted Average | Cytoplasm Texture | Frosted              | 87.66±1.18  | 95.26±1.50  | 91.29±0.27  |
| ConvNeXt-T | Attention        | Cytoplasm Color   | Blue                 | 86.59±4.29  | 84.88±6.02  | 85.49±0.94  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Color   | Blue                 | 87.94±3.01  | 82.24±4.50  | 84.86±1.26  |
| ConvNeXt-T | Concatenation    | Cytoplasm Color   | Blue                 | 85.70±0.69  | 85.03±1.47  | 85.35±0.40  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Color   | Blue                 | 84.89±1.40  | 88.06±1.76  | 86.42±0.41  |
| ConvNeXt-T | Weighted Average | Cytoplasm Color   | Blue                 | 86.84±3.66  | 84.20±4.61  | 85.34±0.67  |
| ConvNeXt-T | Attention        | Cytoplasm Color   | Light Blue           | 99.61±0.08  | 98.99±0.08  | 99.30±0.08  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Color   | Light Blue           | 99.49±0.25  | 98.92±0.16  | 99.21±0.07  |
| ConvNeXt-T | Concatenation    | Cytoplasm Color   | Light Blue           | 99.35±0.25  | 99.19±0.15  | 99.27±0.05  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Color   | Light Blue           | 99.50±0.12  | 99.15±0.18  | 99.32±0.06  |
| ConvNeXt-T | Weighted Average | Cytoplasm Color   | Light Blue           | 99.48±0.21  | 99.02±0.20  | 99.25±0.06  |
| ConvNeXt-T | Attention        | Cytoplasm Color   | Purple Blue          | 80.58±5.46  | 84.90±7.11  | 82.32±0.84  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Color   | Purple Blue          | 78.40±3.31  | 87.55±5.28  | 82.55±0.51  |
| ConvNeXt-T | Concatenation    | Cytoplasm Color   | Purple Blue          | 81.66±0.37  | 83.33±2.26  | 82.47±0.95  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Color   | Purple Blue          | 84.74±1.05  | 82.55±2.28  | 83.60±0.69  |
| ConvNeXt-T | Weighted Average | Cytoplasm Color   | Purple Blue          | 80.51±4.41  | 85.39±7.09  | 82.57±1.28  |
| ConvNeXt-T | Attention        | Cytoplasm Vacuole | No                   | 98.68±0.10  | 98.93±0.05  | 98.80±0.05  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Vacuole | No                   | 98.58±0.04  | 98.90±0.08  | 98.74±0.03  |
| ConvNeXt-T | Concatenation    | Cytoplasm Vacuole | No                   | 98.65±0.07  | 98.97±0.04  | 98.81±0.06  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Vacuole | No                   | 98.74±0.09  | 98.82±0.13  | 98.78±0.03  |
| ConvNeXt-T | Weighted Average | Cytoplasm Vacuole | No                   | 98.60±0.03  | 98.89±0.10  | 98.75±0.04  |
| ConvNeXt-T | Attention        | Cytoplasm Vacuole | Yes                  | 87.12±0.49  | 84.63±1.21  | 85.85±0.66  |
| ConvNeXt-T | Average Pooling  | Cytoplasm Vacuole | Yes                  | 86.71±0.81  | 83.40±0.44  | 85.02±0.26  |
| ConvNeXt-T | Concatenation    | Cytoplasm Vacuole | Yes                  | 87.55±0.51  | 84.22±0.87  | 85.85±0.70  |
| ConvNeXt-T | Max Pooling      | Cytoplasm Vacuole | Yes                  | 86.15±1.23  | 85.31±1.13  | 85.71±0.19  |
| ConvNeXt-T | Weighted Average | Cytoplasm Vacuole | Yes                  | 86.63±1.06  | 83.67±0.38  | 85.12±0.38  |
| ConvNeXt-T | Attention        | Granularity       | No                   | 99.10±0.13  | 99.71±0.07  | 99.40±0.03  |
| ConvNeXt-T | Average Pooling  | Granularity       | No                   | 99.47±0.13  | 99.59±0.13  | 99.53±0.07  |
| ConvNeXt-T | Concatenation    | Granularity       | No                   | 99.30±0.13  | 99.59±0.13  | 99.44±0.11  |
| ConvNeXt-T | Max Pooling      | Granularity       | No                   | 99.18±0.23  | 99.67±0.07  | 99.42±0.09  |
| ConvNeXt-T | Weighted Average | Granularity       | No                   | 99.47±0.13  | 99.59±0.13  | 99.53±0.07  |
| ConvNeXt-T | Attention        | Granularity       | Yes                  | 99.90±0.02  | 99.68±0.05  | 99.79±0.01  |
| ConvNeXt-T | Average Pooling  | Granularity       | Yes                  | 99.85±0.05  | 99.81±0.05  | 99.83±0.02  |
| ConvNeXt-T | Concatenation    | Granularity       | Yes                  | 99.85±0.05  | 99.75±0.05  | 99.80±0.04  |
| ConvNeXt-T | Max Pooling      | Granularity       | Yes                  | 99.88±0.02  | 99.71±0.08  | 99.80±0.03  |
| ConvNeXt-T | Weighted Average | Granularity       | Yes                  | 99.85±0.05  | 99.81±0.05  | 99.83±0.02  |
| ConvNeXt-T | Attention        | Granule Color     | Nil                  | 99.02±0.11  | 99.71±0.07  | 99.36±0.03  |
| ConvNeXt-T | Average Pooling  | Granule Color     | Nil                  | 99.18±0.17  | 99.71±0.07  | 99.45±0.06  |
| ConvNeXt-T | Concatenation    | Granule Color     | Nil                  | 99.38±0.11  | 99.55±0.07  | 99.46±0.09  |
| ConvNeXt-T | Max Pooling      | Granule Color     | Nil                  | 99.22±0.26  | 99.67±0.13  | 99.45±0.11  |
| ConvNeXt-T | Weighted Average | Granule Color     | Nil                  | 99.26±0.20  | 99.63±0.11  | 99.44±0.06  |
| ConvNeXt-T | Attention        | Granule Color     | Pink                 | 98.70±0.40  | 99.29±0.19  | 98.99±0.12  |
| ConvNeXt-T | Average Pooling  | Granule Color     | Pink                 | 98.50±0.18  | 99.49±0.28  | 98.99±0.05  |
| ConvNeXt-T | Concatenation    | Granule Color     | Pink                 | 98.53±0.23  | 99.56±0.14  | 99.04±0.12  |
| ConvNeXt-T | Max Pooling      | Granule Color     | Pink                 | 98.69±0.09  | 99.33±0.19  | 99.01±0.10  |
| ConvNeXt-T | Weighted Average | Granule Color     | Pink                 | 98.66±0.32  | 99.36±0.39  | 99.01±0.07  |
| ConvNeXt-T | Attention        | Granule Color     | Purple               | 99.18±0.43  | 96.08±1.00  | 97.60±0.31  |
| ConvNeXt-T | Average Pooling  | Granule Color     | Purple               | 99.45±0.67  | 95.72±0.25  | 97.55±0.21  |
| ConvNeXt-T | Concatenation    | Granule Color     | Purple               | 98.99±0.39  | 95.99±0.43  | 97.47±0.26  |
| ConvNeXt-T | Max Pooling      | Granule Color     | Purple               | 98.90±0.25  | 96.26±0.43  | 97.56±0.13  |
| ConvNeXt-T | Weighted Average | Granule Color     | Purple               | 99.00±0.94  | 96.35±0.62  | 97.65±0.25  |
| ConvNeXt-T | Attention        | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ConvNeXt-T | Average Pooling  | Granule Color     | Red                  | 100.00±0.00 | 99.96±0.06  | 99.98±0.03  |
| ConvNeXt-T | Concatenation    | Granule Color     | Red                  | 100.00±0.00 | 99.96±0.06  | 99.98±0.03  |
| ConvNeXt-T | Max Pooling      | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ConvNeXt-T | Weighted Average | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ConvNeXt-T | Attention        | Granule Type      | Coarse               | 99.33±0.15  | 99.42±0.27  | 99.38±0.08  |
| ConvNeXt-T | Average Pooling  | Granule Type      | Coarse               | 98.86±0.26  | 99.52±0.15  | 99.19±0.20  |
| ConvNeXt-T | Concatenation    | Granule Type      | Coarse               | 99.05±0.15  | 99.71±0.00  | 99.38±0.08  |
| ConvNeXt-T | Max Pooling      | Granule Type      | Coarse               | 99.05±0.40  | 99.62±0.15  | 99.33±0.20  |
| ConvNeXt-T | Weighted Average | Granule Type      | Coarse               | 98.67±0.40  | 99.62±0.15  | 99.14±0.23  |
| ConvNeXt-T | Attention        | Granule Type      | Nil                  | 99.14±0.11  | 99.59±0.07  | 99.36±0.03  |
| ConvNeXt-T | Average Pooling  | Granule Type      | Nil                  | 99.30±0.17  | 99.51±0.11  | 99.40±0.03  |
| ConvNeXt-T | Concatenation    | Granule Type      | Nil                  | 99.38±0.11  | 99.42±0.07  | 99.40±0.07  |
| ConvNeXt-T | Max Pooling      | Granule Type      | Nil                  | 99.22±0.28  | 99.59±0.07  | 99.40±0.12  |
| ConvNeXt-T | Weighted Average | Granule Type      | Nil                  | 99.30±0.17  | 99.47±0.17  | 99.38±0.11  |
| ConvNeXt-T | Attention        | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ConvNeXt-T | Average Pooling  | Granule Type      | Round                | 99.89±0.00  | 99.96±0.06  | 99.93±0.03  |
| ConvNeXt-T | Concatenation    | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ConvNeXt-T | Max Pooling      | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ConvNeXt-T | Weighted Average | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ConvNeXt-T | Attention        | Granule Type      | Small                | 99.67±0.11  | 99.18±0.11  | 99.42±0.05  |
| ConvNeXt-T | Average Pooling  | Granule Type      | Small                | 99.64±0.14  | 99.18±0.14  | 99.41±0.09  |
| ConvNeXt-T | Concatenation    | Granule Type      | Small                | 99.70±0.09  | 99.34±0.11  | 99.52±0.07  |
| ConvNeXt-T | Max Pooling      | Granule Type      | Small                | 99.77±0.05  | 99.18±0.14  | 99.47±0.07  |
| ConvNeXt-T | Weighted Average | Granule Type      | Small                | 99.64±0.14  | 99.08±0.14  | 99.36±0.12  |