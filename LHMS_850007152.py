"""
File: LHMS_850007152.py
Student: Md Mofazzal Hossain
Purpose: Room reservation and billing system for hospitality management
Date: [Current Date]
"""

import datetime
import os

class AccommodationManager:
    """
    Central controller for property reservation operations.
    Manages room inventory, guest assignments, and financial transactions.
    """
    
    def __init__(self):
        """Reset structure with blank data containers."""
        self.property_units = []  # Storage for room data
        self.active_bookings = []  # Current guest assignments
        self.data_file = "LHMS_850007152.dat"  # Student ID embedded
    
    def present_interface(self):
        """Display operational choices to user."""
        print("\n" + "#" * 48)
        print("           LANGHAM HOTEL MANAGEMENT SYSTEM")
        print("#" * 48)
        print("1. Add Room")
        print("2. Delete Room")
        print("3. Show Room Details")
        print("4. Allocate Room")
        print("5. Show Room Allocation Details")
        print("6. Billing & De-Allocation")
        print("7. Save Room Allocation to File")
        print("8. Show Room Allocation from File")
        print("9. Backup and Clear Room Allocation File")
        print("0. Exit Application")        
        print("#" * 48)
    
    def register_unit(self):
        """Add new accommodation unit to system inventory."""
        print("\n--- UNIT REGISTRATION ---")
        try:
            unit_code = input("Enter unit identifier: ").strip()
            if not unit_code:
                raise ValueError("Unit code required")
            
            # Verify unique identifier
            for unit in self.property_units:
                if unit['code'] == unit_code:
                    print(f"Unit {unit_code} already registered")
                    return
            
            category = input("Enter category (Standard/Premium/Suite): ").strip()
            if not category:
                raise ValueError("Category specification required")
            
            rate_input = input("Enter nightly rate ($): ")
            nightly_rate = float(rate_input)
            if nightly_rate <= 0:
                raise ValueError("Rate must exceed zero")
            if nightly_rate > 9999:
                raise OverflowError("Rate exceeds maximum")
            
            attributes = input("Enter amenities (comma-separated): ").strip()
            
            new_unit = {
                'code': unit_code,
                'category': category,
                'rate': nightly_rate,
                'amenities': attributes,
                'occupied_status': False
            }
            
            self.property_units.append(new_unit)
            print(f"Unit {unit_code} registration complete")
            
        except ValueError as e:
            if "convert" in str(e):
                print("Invalid rate format")
            else:
                print(f"Input issue: {e}")
        except OverflowError:
            print("Rate value excessive")
        except Exception as e:
            print(f"Registration failed: {e}")
    
    def remove_unit(self):
        """Delete unit from system inventory."""
        print("\n--- UNIT REMOVAL ---")
        try:
            if not self.property_units:
                print("Inventory empty")
                return
            
            target_unit = input("Enter unit to remove: ").strip()
            if not target_unit:
                raise ValueError("Unit specification required")
            
            for index, unit in enumerate(self.property_units):
                if unit['code'] == target_unit:
                    if unit['occupied_status']:
                        print(f"Unit {target_unit} currently occupied")
                        return
                    del self.property_units[index]
                    print(f"Unit {target_unit} removed")
                    return
            
            print(f"Unit {target_unit} not located")
            
        except ValueError as e:
            print(f"Input issue: {e}")
        except IndexError:
            print("Unit index invalid")
        except Exception as e:
            print(f"Removal failed: {e}")
    
    def display_inventory(self):
        """Show complete unit inventory with status."""
        print("\n--- INVENTORY OVERVIEW ---")
        try:
            if not self.property_units:
                print("No units in system")
                return
            
            for unit in self.property_units:
                availability = "OCCUPIED" if unit['occupied_status'] else "VACANT"
                print(f"ID: {unit['code']} | Class: {unit['category']} | "
                      f"Rate: ${unit['rate']:.2f} | Status: {availability}")
                print(f"Amenities: {unit['amenities']}")
                print("-" * 45)
                
        except Exception as e:
            print(f"Display error: {e}")
    
    def assign_unit(self):
        """Assign available unit to guest.
        Inputs: prompts for unit code, guest name, nights (int)
        Outputs: appends a booking record to active_bookings
        Exceptions handled: ValueError, ZeroDivisionError, Exception
        """
        print("\n--- GUEST ASSIGNMENT ---")
        try:
            vacant_units = [u for u in self.property_units if not u['occupied_status']]
            
            if not vacant_units:
                print("No vacancies available")
                return
            
            print("Vacant units:")
            for unit in vacant_units:
                print(f"Unit {unit['code']} ({unit['category']}) - ${unit['rate']:.2f}")
            
            unit_selection = input("Select unit: ").strip()
            if not unit_selection:
                raise ValueError("Unit selection required")
            
            guest = input("Guest name: ").strip()
            if not guest:
                raise ValueError("Guest name required")
            
            stay_input = input("Nights reserved: ")
            stay_duration = int(stay_input)
            if stay_duration <= 0:
                raise ValueError("Stay duration invalid")
            if stay_duration > 365:
                raise ValueError("Maximum stay exceeded")
            
            assignment_made = False
            for unit in self.property_units:
                if unit['code'] == unit_selection and not unit['occupied_status']:
                    unit['occupied_status'] = True
                    total_cost = unit['rate'] * stay_duration
                    
                    booking_record = {
                        'unit': unit_selection,
                        'guest': guest,
                        'nights': stay_duration,
                        'cost': total_cost,
                        'assignment_time': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        'unit_class': unit['category']
                    }
                    
                    self.active_bookings.append(booking_record)
                    print(f"Unit {unit_selection} assigned to {guest}")
                    print(f"Total charge: ${total_cost:.2f}")
                    assignment_made = True
                    break
            
            if not assignment_made:
                print(f"Unit {unit_selection} unavailable")
            
        except ValueError as e:
            if "convert" in str(e):
                print("Invalid night count")
            else:
                print(f"Input issue: {e}")
        except ZeroDivisionError:
            print("Calculation error")
        except Exception as e:
            print(f"Assignment failed: {e}")
    
    def show_assignments(self):
        """Display current guest assignments."""
        print("\n--- CURRENT ASSIGNMENTS ---")
        try:
            if not self.active_bookings:
                print("No active assignments")
                return
            
            for assignment in self.active_bookings:
                print(f"Unit: {assignment['unit']} | Guest: {assignment['guest']}")
                print(f"Class: {assignment['unit_class']} | Nights: {assignment['nights']}")
                print(f"Charge: ${assignment['cost']:.2f} | Assigned: {assignment['assignment_time']}")
                print("-" * 45)
                
        except Exception as e:
            print(f"Display error: {e}")
    
    def process_checkout(self):
        """Handle guest departure and billing."""
        print("\n--- CHECKOUT PROCESSING ---")
        try:
            if not self.active_bookings:
                print("No checkouts pending")
                return
            
            checkout_unit = input("Checkout unit: ").strip()
            if not checkout_unit:
                raise ValueError("Unit specification required")
            
            checkout_found = False
            for index, assignment in enumerate(self.active_bookings):
                if assignment['unit'] == checkout_unit:
                    # Generate receipt
                    print("\n" + "=" * 42)
                    print("         GUEST RECEIPT")
                    print("=" * 42)
                    print(f"Guest: {assignment['guest']}")
                    print(f"Unit: {assignment['unit']} ({assignment['unit_class']})")
                    print(f"Duration: {assignment['nights']} nights")
                    print(f"Nightly Rate: ${assignment['cost'] / assignment['nights']:.2f}")
                    print(f"Total: ${assignment['cost']:.2f}")
                    print(f"Arrival: {assignment['assignment_time']}")
                    print(f"Departure: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                    print("=" * 42)
                    print("   Thank you for your visit!")
                    print("=" * 42)
                    
                    # Update unit status
                    for unit in self.property_units:
                        if unit['code'] == checkout_unit:
                            unit['occupied_status'] = False
                            break
                    
                    # Remove assignment
                    del self.active_bookings[index]
                    print(f"Unit {checkout_unit} now available")
                    checkout_found = True
                    break
            
            if not checkout_found:
                print(f"No assignment for unit {checkout_unit}")
            
        except ValueError as e:
            print(f"Input issue: {e}")
        except IndexError:
            print("Assignment index invalid")
        except Exception as e:
            print(f"Checkout failed: {e}")
    
    def export_data(self):
        """Except current assignments to external folder."""
        print("\n--- DATA EXPORT ---")
        try:
            with open(self.data_file, 'w') as output:
                output.write("ACCOMMODATION ASSIGNMENT RECORD\n")
                output.write("=" * 44 + "\n")
                output.write(f"Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                if self.active_bookings:
                    output.write("ACTIVE ASSIGNMENTS:\n")
                    output.write("-" * 28 + "\n")
                    for assignment in self.active_bookings:
                        output.write(f"Unit: {assignment['unit']}\n")
                        output.write(f"Guest: {assignment['guest']}\n")
                        output.write(f"Category: {assignment['unit_class']}\n")
                        output.write(f"Nights: {assignment['nights']}\n")
                        output.write(f"Total: ${assignment['cost']:.2f}\n")
                        output.write(f"Assigned: {assignment['assignment_time']}\n")
                        output.write("-" * 28 + "\n")
                else:
                    output.write("No active assignments\n")
                
                output.write(f"\nTotal Units: {len(self.property_units)}\n")
                output.write(f"Occupied: {len(self.active_bookings)}\n")
                output.write(f"Available: {len(self.property_units) - len(self.active_bookings)}\n")
            
            print(f"Data exported to {self.data_file}")
            
        except IOError:
            print("File write error")
        except PermissionError:
            print("File access denied")
        except Exception as e:
            print(f"Export failed: {e}")
    
    def import_data(self):
        """Read and show assignment history from file."""
        print("\n--- DATA IMPORT ---")
        try:
            if not os.path.exists(self.data_file):
                raise FileNotFoundError(f"File {self.data_file} missing")
            
            with open(self.data_file, 'r') as input_file:
                file_content = input_file.read()
                if not file_content.strip():
                    print("File empty")
                    return
                
                print("\n--- IMPORTED DATA ---")
                print(file_content)
                
        except FileNotFoundError:
            print("Source file not found")
        except IOError:
            print("File read error")
        except PermissionError:
            print("File access denied")
        except Exception as e:
            print(f"Import failed: {e}")
    
    def archive_data(self):
        """Create backup and clear main data file."""
        print("\n--- DATA ARCHIVAL ---")
        try:
            if not os.path.exists(self.data_file):
                raise FileNotFoundError("No data to archive")
            
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            archive_name = f"LHMS_850007152_Archive_{timestamp}.dat"
            
            # Copy content to archive
            with open(self.data_file, 'r') as source:
                original_content = source.read()
            
            with open(archive_name, 'w') as archive:
                archive.write(f"ARCHIVE: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                archive.write("=" * 44 + "\n")
                archive.write(original_content)
            
            # Perfect innovative
            open(self.data_file, 'w').close()
            
            print(f"Archive created: {archive_name}")
            print("Original file cleared")
            
        except FileNotFoundError:
            print("Source file missing")
        except IOError:
            print("File operation error")
        except PermissionError:
            print("File access denied")
        except Exception as e:
            print(f"Archival failed: {e}")
    
    def start_application(self):
        """Key request control circle."""
        print("LANGHAM HOTEL MANAGEMENT SYSTEM")
        
        while True:
            self.present_interface()
            
            try:
                selection = input("\nEnter selection: ").strip()
                
                if selection == '0':
                    print("\nApplication terminated")
                    break
                elif selection == '1':
                    self.register_unit()
                elif selection == '2':
                    self.remove_unit()
                elif selection == '3':
                    self.display_inventory()
                elif selection == '4':
                    self.assign_unit()
                elif selection == '5':
                    self.show_assignments()
                elif selection == '6':
                    self.process_checkout()
                elif selection == '7':
                    self.export_data()
                elif selection == '8':
                    self.import_data()
                elif selection == '9':
                    self.archive_data()
                else:
                    print("Invalid selection")
                
                input("\nContinue...")
                
            except KeyboardInterrupt:
                print("\nUser interruption")
                break
            except EOFError:
                print("\nInput error")
                break
            except Exception as e:
                print(f"System Error: {e}")
                input("Continue...")

def launch_system():
    """System initialization point."""
    try:
        system = AccommodationManager()
        system.start_application()
        
    except ImportError:
        print("Module load failure")
    except NameError:
        print("Component missing")
    except Exception as e:
        print(f"Startup failure: {e}")

if __name__ == "__main__":
    launch_system()
