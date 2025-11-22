from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
import os
import time

def process_documents(source_file, target_file, target_doc_name, font_name, font_size):
    # === Read Source Document === #
    print("Reading source document...")
    try:
        source_doc = Document(source_file)
        print(f"✅ Successfully loaded {source_file}")
        
        # Display some basic info about the source document
        para_count = len(source_doc.paragraphs)
        print(f"Source document contains {para_count} paragraphs")
        
        # Show first few paragraphs as preview
        print("\n--- Source Document Preview ---")
        for i, para in enumerate(source_doc.paragraphs[:3]):
            if para.text.strip():
                print(f"Para {i+1}: {para.text.strip()[:80]}...")
        if para_count > 3:
            print("...")
        print("--- End Preview ---\n")
        
    except FileNotFoundError:
        print(f"Error: {source_file} not found. Please ensure the file exists in the current directory.")
        raise
    except Exception as e:
        print(f"Error loading {source_file}: {e}")
        raise

    # === Read Target Document === #
    print("Reading target document...")
    try:
        target_doc = Document(target_file)
        print(f"✅ Successfully loaded {target_file}")
        print(f"Target document will be used as base (preserving headers/footers)")
        
    except FileNotFoundError:
        print(f"Error: {target_file} not found. Please ensure the file exists in the current directory.")
        raise
    except Exception as e:
        print(f"Error loading {target_file}: {e}")
        raise

    print(f"\nProcessing:")
    print(f"Source content: {source_file}")
    print(f"Target base (headers/footers preserved): {target_file}")
    print(f"Output: {target_doc_name}")
    print(f"Font: {font_name}")
    print(f"Size: {font_size}")

    # === Use Target Document as Base === #
    doc = target_doc
    print("🔄 Using target document as base, will migrate source content...")

    # === Clear Target Document Body Content (Keep Headers/Footers) === #
    print("🔄 Clearing target document body content...")
    # Remove all paragraphs from body (but keep headers/footers intact)
    for para in doc.paragraphs[:]:
        p = para._element
        p.getparent().remove(p)

    # Remove all tables from body
    for table in doc.tables[:]:
        t = table._element
        t.getparent().remove(t)

    print("✅ Target document body cleared, headers/footers preserved")

    # === Helper: Convert Twips to cm === #
    def twips_to_cm(twips):
        return round(twips / 567.0, 2) if twips else 0

    # === Apply Font to All Styles === #
    print("🔄 Updating document styles...")
    for style in doc.styles:
        if style.type == 1:  # Paragraph style
            if style.font:
                style.font.name = font_name
                style.font.size = Pt(font_size)
                try:
                    style.element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
                except:
                    pass

    # === Apply Font to Numbering Definitions === #
    def update_numbering_fonts(doc, font_name, font_size):
        """Update fonts in all numbering definitions to specified font and size"""
        try:
            numbering_part = doc.part.numbering_part
            if numbering_part is not None:
                numbering_root = numbering_part.element
                
                rPr_elements = []
                for elem in numbering_root.iter():
                    if elem.tag == qn('w:rPr'):
                        rPr_elements.append(elem)
                
                for rPr in rPr_elements:
                    rFonts = rPr.find(qn('w:rFonts'))
                    if rFonts is None:
                        rFonts = rPr.makeelement(qn('w:rFonts'))
                        rPr.insert(0, rFonts)
                    
                    rFonts.set(qn('w:ascii'), font_name)
                    rFonts.set(qn('w:hAnsi'), font_name)
                    rFonts.set(qn('w:eastAsia'), font_name)
                    rFonts.set(qn('w:cs'), font_name)
                    
                    font_size_half_points = str(font_size * 2)
                    sz = rPr.find(qn('w:sz'))
                    if sz is None:
                        sz = rPr.makeelement(qn('w:sz'))
                        rPr.append(sz)
                    sz.set(qn('w:val'), font_size_half_points)
                    
                    szCs = rPr.find(qn('w:szCs'))
                    if szCs is None:
                        szCs = rPr.makeelement(qn('w:szCs'))
                        rPr.append(szCs)
                    szCs.set(qn('w:val'), font_size_half_points)
                
                if rPr_elements:
                    print(f"✅ Numbering fonts updated ({len(rPr_elements)} elements)")
        except Exception as e:
            print(f"⚠️ Could not update numbering fonts: {e}")

    update_numbering_fonts(doc, font_name, font_size)

    # === Transfer Source Content to Target Document === #
    def transfer_source_content(target_doc, source_doc, font_name, font_size):
        """Transfer all content from source document to target document"""
        print("🔄 Transferring source content to target document...")
        
        content_transferred = 0
        
        # Transfer paragraphs
        for i, source_para in enumerate(source_doc.paragraphs):
            # Show progress for first few paragraphs
            if i < 3:
                print(f"Transferring paragraph {i+1}: {source_para.text.strip()[:50]}...")
            
            # Create new paragraph in target
            new_para = target_doc.add_paragraph()
            
            # Copy paragraph text and formatting
            if source_para.runs:
                # Copy each run to preserve inline formatting
                for run in source_para.runs:
                    new_run = new_para.add_run(run.text)
                    
                    # Apply specified font
                    new_run.font.name = font_name
                    new_run.font.size = Pt(font_size)
                    try:
                        new_run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
                    except:
                        pass
                    
                    # Preserve other formatting
                    if run.bold is not None:
                        new_run.bold = run.bold
                    if run.italic is not None:
                        new_run.italic = run.italic
                    if run.underline is not None:
                        new_run.underline = run.underline
            else:
                # Handle paragraph with no runs
                if source_para.text:
                    new_run = new_para.add_run(source_para.text)
                    new_run.font.name = font_name
                    new_run.font.size = Pt(font_size)
                    try:
                        new_run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
                    except:
                        pass
            
            # Try to preserve paragraph style
            try:
                if source_para.style:
                    new_para.style = source_para.style
            except:
                pass
            
            # Try to preserve paragraph alignment
            try:
                if source_para.alignment is not None:
                    new_para.alignment = source_para.alignment
            except:
                pass
            
            content_transferred += 1
        
        print(f"✅ Transferred {content_transferred} paragraphs")
        
        # Transfer tables
        tables_transferred = 0
        for source_table in source_doc.tables:
            print(f"Transferring table {tables_transferred + 1}...")
            
            # Create new table with same dimensions
            rows = len(source_table.rows)
            cols = len(source_table.columns) if source_table.rows else 0
            
            if rows > 0 and cols > 0:
                new_table = target_doc.add_table(rows=rows, cols=cols)
                
                # Copy table content
                for row_idx, source_row in enumerate(source_table.rows):
                    for col_idx, source_cell in enumerate(source_row.cells):
                        target_cell = new_table.cell(row_idx, col_idx)
                        
                        # Clear target cell
                        target_cell.text = ""
                        for para in target_cell.paragraphs[1:]:
                            p = para._element
                            p.getparent().remove(p)
                        
                        # Copy cell content
                        for para_idx, source_para in enumerate(source_cell.paragraphs):
                            if para_idx == 0:
                                # Use existing first paragraph
                                target_para = target_cell.paragraphs[0]
                            else:
                                # Add new paragraph
                                target_para = target_cell.add_paragraph()
                            
                            # Copy paragraph content with formatting
                            if source_para.runs:
                                for run in source_para.runs:
                                    new_run = target_para.add_run(run.text)
                                    new_run.font.name = font_name
                                    new_run.font.size = Pt(font_size)
                                    try:
                                        new_run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
                                    except:
                                        pass
                                    
                                    # Preserve formatting
                                    if run.bold is not None:
                                        new_run.bold = run.bold
                                    if run.italic is not None:
                                        new_run.italic = run.italic
                                    if run.underline is not None:
                                        new_run.underline = run.underline
                            else:
                                if source_para.text:
                                    new_run = target_para.add_run(source_para.text)
                                    new_run.font.name = font_name
                                    new_run.font.size = Pt(font_size)
                                    try:
                                        new_run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
                                    except:
                                        pass
                
                tables_transferred += 1
        
        if tables_transferred > 0:
            print(f"✅ Transferred {tables_transferred} tables")
        
        return content_transferred, tables_transferred

    # Transfer all content from source to target
    paragraphs_count, tables_count = transfer_source_content(doc, source_doc, font_name, font_size)

    # === Update Headers and Footers Fonts === #
    def update_header_footer_fonts(doc, font_name, font_size):
        """Update fonts in headers and footers while preserving content"""
        print("🔄 Updating header and footer fonts...")
        
        sections_updated = 0
        for section in doc.sections:
            # Update header fonts
            if section.header:
                for para in section.header.paragraphs:
                    for run in para.runs:
                        run.font.name = font_name
                        run.font.size = Pt(font_size)
                        try:
                            run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
                        except:
                            pass
            
            # Update footer fonts
            if section.footer:
                for para in section.footer.paragraphs:
                    for run in para.runs:
                        run.font.name = font_name
                        run.font.size = Pt(font_size)
                        try:
                            run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
                        except:
                            pass
            
            sections_updated += 1
        
        print(f"✅ Updated fonts in headers/footers for {sections_updated} sections")

    # Update header and footer fonts
    update_header_footer_fonts(doc, font_name, font_size)

    # === Safe Save Function === #
    def safe_save_document(doc, target_path, max_attempts=3):
        """Safely save document with retry mechanism and error handling"""
        for attempt in range(max_attempts):
            try:
                if os.path.exists(target_path):
                    temp_name = target_path + ".temp_check"
                    try:
                        os.rename(target_path, temp_name)
                        os.rename(temp_name, target_path)
                    except OSError:
                        print(f"⚠️ {target_path} is currently open in another application.")
                        if attempt < max_attempts - 1:
                            # In automated mode we can't ask for input, so we just wait
                            time.sleep(1)
                            continue
                        else:
                            break
                
                doc.save(target_path)
                print(f"\n✅ Document migration complete!")
                print(f"✅ Source content from: {source_file}")
                print(f"✅ Target headers/footers preserved from: {target_file}")
                print(f"✅ All fonts changed to: {font_name}, size {font_size}")
                print(f"✅ Final document saved as: {target_path}")
                return True
                
            except PermissionError as e:
                print(f"⚠️ Permission error: {e}")
                if attempt < max_attempts - 1:
                    time.sleep(1)
                    continue
                else:
                    break
            except Exception as e:
                print(f"⚠️ Unexpected error saving document: {e}")
                break
        
        # Try alternative filename if saving failed
        base_name = os.path.splitext(target_path)[0]
        extension = os.path.splitext(target_path)[1]
        counter = 1
        
        while counter <= 10:
            alternative_name = f"{base_name}_v{counter}{extension}"
            try:
                doc.save(alternative_name)
                print(f"\n✅ Document migration complete!")
                print(f"✅ Source content migrated with target headers/footers preserved")
                print(f"✅ All fonts changed to: {font_name}, size {font_size}")
                print(f"✅ Original target was locked, saved as: {alternative_name}")
                return True
            except (PermissionError, OSError):
                counter += 1
                continue
            except Exception as e:
                print(f"⚠️ Error saving as {alternative_name}: {e}")
                counter += 1
                continue
        
        print(f"❌ Failed to save document after multiple attempts.")
        return False

    # Save the document
    return safe_save_document(doc, target_doc_name)

if __name__ == "__main__":
    # === Read Source Document === #
    source_file = "source.docx"
    target_file = "Target.docx"
    
    # === Get User Input === #
    print("Now specify the document details:")
    target_doc_name = input("Enter output document name (default: Target.docx): ").strip()
    if not target_doc_name:
        target_doc_name = target_file
    elif not target_doc_name.endswith('.docx'):
        target_doc_name += '.docx'
    
    font_name = input("Enter font name (default: Times New Roman): ").strip()
    if not font_name:
        font_name = "Times New Roman"
    
    font_size_input = input("Enter font size (default: 12): ").strip()
    if not font_size_input:
        font_size = 12
    else:
        try:
            font_size = int(font_size_input)
        except ValueError:
            print("Invalid font size. Using default size 12.")
            font_size = 12
            
    process_documents(source_file, target_file, target_doc_name, font_name, font_size)