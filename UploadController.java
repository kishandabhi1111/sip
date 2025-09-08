package com.example.taskuploader.controller;

import com.example.taskuploader.model.Task;
import com.example.taskuploader.repository.TaskRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.util.List;
import java.util.Optional;

@RestController
@CrossOrigin(origins = "*")
@RequestMapping("/tasks")
public class UploadController {

    @Autowired
    private TaskRepository taskRepo;

    @PostMapping("/upload")
    public ResponseEntity<String> uploadFile(@RequestParam("title") String title,
                                             @RequestParam("desc") String desc,
                                             @RequestParam(value = "file", required = false) MultipartFile file) {
        try {
            Task task = new Task();
            task.setTitle(title);
            task.setDescription(desc);

            if (file != null && !file.isEmpty()) {
                task.setFileData(file.getBytes());
                task.setFileName(file.getOriginalFilename());
            }

            taskRepo.save(task);
            return ResponseEntity.ok("Task saved successfully!");
        } catch (IOException e) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body("Error uploading file.");
        }
    }

    @GetMapping("/view")
    public List<Task> getAllTasks() {
        return taskRepo.findAll();
    }

    @GetMapping("/view/{id}")
    public ResponseEntity<Task> getTaskById(@PathVariable Long id) {
        Optional<Task> task = taskRepo.findById(id);
        return task.map(ResponseEntity::ok).orElseGet(() -> ResponseEntity.notFound().build());
    }

    @PutMapping("/update/{id}")
    public ResponseEntity<String> updateTask(@PathVariable Long id,
                                             @RequestParam("title") String title,
                                             @RequestParam("desc") String desc,
                                             @RequestParam(value = "file", required = false) MultipartFile file) {
        Optional<Task> optionalTask = taskRepo.findById(id);

        if (optionalTask.isPresent()) {
            try {
                Task task = optionalTask.get();
                task.setTitle(title);
                task.setDescription(desc);

                if (file != null && !file.isEmpty()) {
                    task.setFileData(file.getBytes());
                    task.setFileName(file.getOriginalFilename());
                }

                taskRepo.save(task);
                return ResponseEntity.ok("Task updated successfully!");
            } catch (IOException e) {
                return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body("Error updating task: " + e.getMessage());
            }
        } else {
            return ResponseEntity.notFound().build();
        }
    }

    @DeleteMapping("/delete/{id}")
    public ResponseEntity<String> deleteTask(@PathVariable Long id) {
        if (taskRepo.existsById(id)) {
            taskRepo.deleteById(id);
            return ResponseEntity.ok("Task deleted successfully!");
        } else {
            return ResponseEntity.notFound().build();
        }
    }
}
