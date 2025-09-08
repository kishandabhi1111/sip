package com.example.taskuploader.repository;

import com.example.taskuploader.model.Task;
import org.springframework.data.jpa.repository.JpaRepository;

public interface TaskRepository extends JpaRepository<Task, Long> {
}
