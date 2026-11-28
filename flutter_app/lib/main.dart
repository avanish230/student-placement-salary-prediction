
import 'package:flutter/material.dart';
import 'placement_form.dart';
import 'salary_form.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Student Placement Prediction',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: Colors.blue,
        ),
        useMaterial3: true,
      ),
      home: const HomeScreen(),
    );
  }
}

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Placement Predictor'),
        backgroundColor: Colors.blue,
        foregroundColor: Colors.white,
      ),

      body: Padding(
        padding: const EdgeInsets.all(20),

        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [

            const SizedBox(height: 20),

            const Text(
              'Welcome Student!',
              style: TextStyle(
                fontSize: 26,
                fontWeight: FontWeight.bold,
              ),
            ),

            const SizedBox(height: 10),

            const Text(
              'Predict your placement and estimated salary using Machine Learning.',
              style: TextStyle(fontSize: 16),
            ),

            const SizedBox(height: 30),

            const Text(
              'Choose Prediction',
              style: TextStyle(
                fontSize: 20,
                fontWeight: FontWeight.bold,
              ),
            ),

            const SizedBox(height: 20),

            // Placement Prediction Card
            Card(
              child: ListTile(
                leading: const Icon(
                  Icons.school,
                  color: Colors.blue,
                  size: 35,
                ),
                title: const Text('Placement Prediction'),
                subtitle: const Text(
                  'Check your placement chances',
                ),
                trailing: const Icon(Icons.arrow_forward_ios),

                onTap: () {
                  Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (context) => const PlacementForm(),
                    ),
                  );
                },
              ),
            ),

            // Salary Prediction Card
            Card(
              child: ListTile(
                leading: const Icon(
                  Icons.currency_rupee,
                  color: Colors.green,
                  size: 35,
                ),
                title: const Text('Salary Prediction'),
                subtitle: const Text(
                  'Estimate your expected salary',
                ),
                trailing: const Icon(Icons.arrow_forward_ios),

                onTap: () {
                  Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (context) => const SalaryForm(),
                    ),
                  );
                },
              ),
            ),
          ],
        ),
      ),
    );
  }
}
