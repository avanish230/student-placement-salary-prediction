
import 'package:flutter/material.dart';
import 'api_service.dart';

class PlacementForm extends StatefulWidget {
  const PlacementForm({super.key});

  @override
  State<PlacementForm> createState() => _PlacementFormState();
}

class _PlacementFormState extends State<PlacementForm> {

  final sscController = TextEditingController();
  final hscController = TextEditingController();
  final degreeController = TextEditingController();
  final etestController = TextEditingController();
  final mbaController = TextEditingController();

  String gender = 'M';
  String sscBoard = 'Central';
  String hscBoard = 'Central';
  String hscStream = 'Commerce';
  String degreeType = 'Comm&Mgmt';
  String workExperience = 'No';
  String specialisation = 'Mkt&Fin';
  bool isLoading = false;

  @override
  void dispose() {
    sscController.dispose();
    hscController.dispose();
    degreeController.dispose();
    etestController.dispose();
    mbaController.dispose();
    super.dispose();
  }

  Widget buildDropdown(
      String label,
      String value,
      List<String> options,
      Function(String) onChanged,
      ) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 18),
      child: DropdownButtonFormField<String>(
        value: value,
        decoration: InputDecoration(
          labelText: label,
          border: const OutlineInputBorder(),
        ),
        items: options.map((option) {
          return DropdownMenuItem(
            value: option,
            child: Text(option),
          );
        }).toList(),
        onChanged: (newValue) {
          if (newValue != null) {
            onChanged(newValue);
          }
        },
      ),
    );
  }

  Widget buildTextField(
      String label,
      TextEditingController controller,
      ) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 18),
      child: TextField(
        controller: controller,
        keyboardType: const TextInputType.numberWithOptions(
          decimal: true,
        ),
        decoration: InputDecoration(
          labelText: label,
          hintText: 'Enter percentage',
          border: const OutlineInputBorder(),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Placement Prediction'),
        backgroundColor: Colors.blue,
        foregroundColor: Colors.white,
      ),

      body: SingleChildScrollView(
        padding: const EdgeInsets.all(20),

        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [

            const Text(
              'Enter Student Details',
              style: TextStyle(
                fontSize: 24,
                fontWeight: FontWeight.bold,
              ),
            ),

            const SizedBox(height: 25),

            buildDropdown(
              'Gender',
              gender,
              ['M', 'F'],
                  (value) => setState(() => gender = value),
            ),

            buildTextField('SSC Percentage', sscController),

            buildDropdown(
              'SSC Board',
              sscBoard,
              ['Central', 'Others'],
                  (value) => setState(() => sscBoard = value),
            ),

            buildTextField('HSC Percentage', hscController),

            buildDropdown(
              'HSC Board',
              hscBoard,
              ['Central', 'Others'],
                  (value) => setState(() => hscBoard = value),
            ),

            buildDropdown(
              'HSC Stream',
              hscStream,
              ['Commerce', 'Science', 'Arts'],
                  (value) => setState(() => hscStream = value),
            ),

            buildTextField('Degree Percentage', degreeController),

            buildDropdown(
              'Degree Type',
              degreeType,
              ['Sci&Tech', 'Comm&Mgmt', 'Others'],
                  (value) => setState(() => degreeType = value),
            ),

            buildDropdown(
              'Work Experience',
              workExperience,
              ['Yes', 'No'],
                  (value) => setState(() => workExperience = value),
            ),

            buildTextField('E-test Percentage', etestController),

            buildDropdown(
              'Specialisation',
              specialisation,
              ['Mkt&HR', 'Mkt&Fin'],
                  (value) => setState(() => specialisation = value),
            ),

            buildTextField('MBA Percentage', mbaController),

            const SizedBox(height: 10),


            SizedBox(
              width: double.infinity,
              height: 50,
              child: ElevatedButton(
                onPressed: isLoading ? null : () async {

                  if (sscController.text.isEmpty ||
                      hscController.text.isEmpty ||
                      degreeController.text.isEmpty ||
                      etestController.text.isEmpty ||
                      mbaController.text.isEmpty) {

                    ScaffoldMessenger.of(context).showSnackBar(
                      const SnackBar(content: Text('Please fill all fields')),
                    );
                    return;
                  }

                  setState(() {
                    isLoading = true;
                  });

                  try {
                    Map<String, dynamic> studentData = {
                      'gender': gender,
                      'ssc_p': double.parse(sscController.text),
                      'ssc_b': sscBoard,
                      'hsc_p': double.parse(hscController.text),
                      'hsc_b': hscBoard,
                      'hsc_s': hscStream,
                      'degree_p': double.parse(degreeController.text),
                      'degree_t': degreeType,
                      'workex': workExperience,
                      'etest_p': double.parse(etestController.text),
                      'specialisation': specialisation,
                      'mba_p': double.parse(mbaController.text),
                    };

                    debugPrint('Sending student data: $studentData');

                    final result = await ApiService.predictPlacement(studentData);

                    debugPrint('API Response: $result');

                    if (!mounted) return;

                    showDialog(
                      context: context,
                      builder: (context) => AlertDialog(
                        title: const Text('Placement Result'),
                        content: Text(
                          result['placement_prediction'].toString(),
                        ),
                        actions: [
                          TextButton(
                            onPressed: () => Navigator.pop(context),
                            child: const Text('OK'),
                          ),
                        ],
                      ),
                    );

                  } catch (error) {
                    debugPrint('API Error: $error');

                    if (!mounted) return;

                    ScaffoldMessenger.of(context).showSnackBar(
                      SnackBar(content: Text('Error: $error')),
                    );

                  } finally {
                    if (mounted) {
                      setState(() {
                        isLoading = false;
                      });
                    }
                  }
                },

                child: isLoading
                    ? const CircularProgressIndicator(color: Colors.white)
                    : const Text(
                  'Predict Placement',
                  style: TextStyle(fontSize: 17),
                ),
              ),
            ),

            const SizedBox(height: 20),
          ],
        ),
      ),
    );
  }
}
